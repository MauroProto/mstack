#!/usr/bin/env bash
# Installs mstack in every supported coding agent found on this machine.
#
#   curl -fsSL https://raw.githubusercontent.com/MauroProto/mstack/main/install.sh | bash
#
# Options (after `bash -s --` when piped):
#   --only a,b     install only in these tools: claude, codex, droid, gemini, antigravity, cursor, opencode
#   --check       inspect local skill paths and rules without changing files
#   --dry-run      print what would run, change nothing
#   --uninstall    remove mstack from the tools instead
#   --no-rules     do not add the base rules to the tool's global instructions file
#
# Safe to run again: it updates what is already installed.

set -u

REPO="MauroProto/mstack"
URL="https://github.com/$REPO"
CLONE="${MSTACK_HOME:-$HOME/.mstack}"
SKILLS="mstack plan architect security design motion learn ml games"

only=""
dry=0
check=0
uninstall=0
rules=1
while [ $# -gt 0 ]; do
  case "$1" in
    --only) [ "$#" -ge 2 ] || { echo "--only needs a list" >&2; exit 2; }; only=",$2,"; shift 2 ;;
    --only=*) only=",${1#--only=},"; shift ;;
    --check) check=1; shift ;;
    --dry-run) dry=1; shift ;;
    --uninstall) uninstall=1; shift ;;
    --no-rules) rules=0; shift ;;
    -h|--help) sed -n '2,12p' "$0" 2>/dev/null | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) echo "unknown option: $1" >&2; exit 2 ;;
  esac
done

if [ "$check" -eq 1 ] && { [ "$uninstall" -eq 1 ] || [ "$dry" -eq 1 ]; }; then
  echo "Use --check separately from --uninstall and --dry-run." >&2
  exit 2
fi

done_list=""
failed_list=""
skipped_list=""
kept_list=""
cloned=0

wanted() { [ -z "$only" ] || case "$only" in *",$1,"*) return 0 ;; *) return 1 ;; esac; }
has() { command -v "$1" >/dev/null 2>&1; }

# run <command...>: prints the command, runs it unless --dry-run, returns its status.
run() {
  echo "    $*"
  [ "$dry" -eq 1 ] && return 0
  "$@" </dev/null >/dev/null 2>&1
}

run_yes() { # for a command that asks one confirmation and has no flag to skip it
  echo "    $*"
  [ "$dry" -eq 1 ] && return 0
  printf 'Y\n' | "$@" >/dev/null 2>&1
}

report() { # report <tool> <status>
  if [ "$2" -eq 0 ]; then done_list="$done_list $1"; else failed_list="$failed_list $1"; fi
}

# Tools with a plugin command -------------------------------------------------

do_claude() {
  if [ "$uninstall" -eq 1 ]; then
    run claude plugin uninstall mstack@mstack &&
    run claude plugin marketplace remove mstack
    return $?
  fi
  # add and install also exit 0 when mstack is already there, so the update always runs after them
  run claude plugin marketplace add "$REPO" || return 1
  run claude plugin marketplace update mstack &&
    run claude plugin install mstack@mstack &&
    run claude plugin update mstack@mstack
}

do_codex() {
  if [ "$uninstall" -eq 1 ]; then
    run codex plugin remove mstack@mstack &&
    run codex plugin marketplace remove mstack &&
    set_rules "${CODEX_HOME:-$HOME/.codex}/AGENTS.md"
    return $?
  fi
  run codex plugin marketplace add "$REPO" || return 1
  run codex plugin marketplace upgrade mstack &&
    run codex plugin add mstack@mstack &&
    set_rules "${CODEX_HOME:-$HOME/.codex}/AGENTS.md"
}

do_droid() {
  if [ "$uninstall" -eq 1 ]; then
    run droid plugin uninstall mstack@mstack &&
    set_rules "$HOME/.factory/AGENTS.md"
    return $?
  fi
  # add fails when the marketplace is already there, so then it is refreshed
  run droid plugin marketplace add "$URL" || run droid plugin marketplace update mstack || return 1
  { run droid plugin install mstack@mstack || run droid plugin update mstack@mstack; } && set_rules "$HOME/.factory/AGENTS.md"
}

do_gemini() {
  if [ "$uninstall" -eq 1 ]; then
    run gemini extensions uninstall mstack
    return $?
  fi
  run gemini extensions install "$URL" --consent --auto-update || run_yes gemini extensions update mstack
}

do_antigravity() {
  if [ "$uninstall" -eq 1 ]; then
    run agy plugin uninstall mstack
    return $?
  fi
  run agy plugin install "$URL"
}

# Tools that read a folder of skills ------------------------------------------

validate_skills() {
  local dir="$1" name bad=0
  for name in $SKILLS; do
    if [ ! -s "$dir/$name/SKILL.md" ] || ! grep -Eq "^name: $name[[:space:]]*$" "$dir/$name/SKILL.md"; then
      echo "    missing or invalid: $dir/$name/SKILL.md" >&2
      bad=1
    fi
  done
  return "$bad"
}

# Some awk versions silently drop everything after a NUL on each line.
check_text() (
  set -o pipefail
  if ! LC_ALL=C tr -d '\000' < "$1" | cmp -s - "$1"; then
    echo "    cannot read $1 as plain text, check the encoding" >&2
    return 1
  fi
)

validate_rules() {
  if [ ! -f "$1" ] || ! grep -q '[^[:space:]]' "$1"; then
    echo "    missing or empty rules: $1" >&2
    return 1
  fi
  check_text "$1"
}

clone() {
  [ "$cloned" -eq 1 ] && return 0
  if [ -d "$CLONE/.git" ]; then
    run git -C "$CLONE" pull --ff-only || return 1
  else
    run git clone --depth 1 "$URL" "$CLONE" || return 1
  fi
  if [ "$dry" -eq 0 ]; then
    validate_skills "$CLONE/skills" || return 1
    [ "$rules" -eq 0 ] || validate_rules "$CLONE/skills/mstack/RULES.md" || return 1
  fi
  cloned=1
}

link_skills() {
  local dir="$1" name target source bad=0
  if [ "$dry" -eq 0 ] && [ "$uninstall" -eq 0 ]; then
    mkdir -p "$dir" || return 1
  fi
  for name in $SKILLS; do
    target="$dir/$name"
    source="$CLONE/skills/$name"
    if [ -L "$target" ] && [ "$(readlink "$target")" = "$source" ]; then
      if [ "$uninstall" -eq 1 ]; then
        echo "    remove $target"
        [ "$dry" -eq 1 ] || rm "$target" || bad=1
      fi
      continue
    fi
    [ "$uninstall" -eq 1 ] && continue
    if [ -L "$target" ] || [ -e "$target" ]; then
      kept_list="$kept_list $target"
      if [ ! -s "$target/SKILL.md" ]; then
        echo "    broken link or incomplete skill, left untouched: $target" >&2
        bad=1
      else
        echo "    kept existing skill: $target"
      fi
      continue
    fi
    echo "    ln -s $source $target"
    [ "$dry" -eq 1 ] || ln -s "$source" "$target" || bad=1
  done
  if [ "$uninstall" -eq 0 ] && [ "$dry" -eq 0 ]; then
    validate_skills "$dir" || return 1
  fi
  return "$bad"
}

do_folder() {
  if [ "$uninstall" -eq 0 ]; then clone || return 1; fi
  link_skills "$1"
}

START="<!-- mstack:start -->"
END="<!-- mstack:end -->"

# Replace one complete block in place. Keep the original bytes outside it,
# including blank lines, CRLF and a final line with no newline.
render_rules() {
  local input="$1" source="$2" size
  check_text "$input" || return 1
  size=$(wc -c < "$input") || return 1
  LC_ALL=C MSTACK_RULES="$source" awk -v start="$START" -v end="$END" -v size="$size" -v remove="$uninstall" '
    function fail() { invalid=1; exit 1 }
    BEGIN {
      nl="\n"
      if (!remove) {
        file=ENVIRON["MSTACK_RULES"]
        while ((read_status=(getline line < file)) > 0) {
          sub(/\r$/, "", line)
          if (line==start || line==end) fail()
          if (line ~ /[^[:space:]]/) content=1
          lines[++count]=line
        }
        if (read_status<0 || !content) fail()
        close(file)
      }
    }
    {
      consumed+=length($0)+1
      terminator=(consumed>size ? "" : "\n")
      if (NR==1 && /\r$/) nl="\r\n"
      clean=$0
      sub(/\r$/, "", clean)
      if (clean==start) {
        if (opened++) fail()
        inside=1
        nl=($0 ~ /\r$/ ? "\r\n" : "\n")
      } else if (clean==end) {
        if (!inside) fail()
        inside=0
        last=($0 ~ /\r$/ ? "\r\n" : terminator)
      } else if (clean ~ /^[[:space:]]*<!--[[:space:]]*mstack:(start|end)/) {
        fail()
      } else if (!inside) {
        if (opened) after=after $0 terminator
        else before=before $0 terminator
      }
    }
    END {
      if (invalid || inside) exit 1
      if (!remove) {
        block=start nl
        for (i=1; i<=count; i++) block=block lines[i] nl
        block=block end (opened ? last : nl)
      }
      if (!opened && before!="" && terminator=="") printf "%s%s", block, before
      else printf "%s%s%s", before, block, after
    }
  ' "$input"
}

write_rules() (
  local file="$1" source="$CLONE/skills/mstack/RULES.md" tmp input=/dev/null
  if [ -L "$file" ] || { [ -e "$file" ] && [ ! -f "$file" ]; }; then
    echo "    refusing to replace a link or special file: $file" >&2
    return 1
  fi
  if [ -f "$file" ]; then input="$file"; elif [ "$uninstall" -eq 1 ]; then return 0; fi
  mkdir -p "$(dirname "$file")" || return 1
  tmp=$(mktemp "$file.mstack.XXXXXX") || return 1
  trap 'rm -f "$tmp"' EXIT
  if [ "$input" = "$file" ]; then
    cp -p "$file" "$tmp" || return 1
  fi
  if ! render_rules "$input" "$source" > "$tmp"; then
    echo "    cannot safely update $file, check the mstack markers and RULES.md" >&2
    return 1
  fi
  if cmp -s "$input" "$tmp"; then return 0; fi
  if [ "$uninstall" -eq 1 ] && [ ! -s "$tmp" ]; then
    rm "$file"
  else
    mv "$tmp" "$file"
  fi
)

set_rules() {
  [ "$rules" -eq 1 ] || return 0
  if [ "$uninstall" -eq 1 ]; then
    echo "    remove the mstack block from $1"
  else
    clone || return 1
    echo "    update the mstack block in $1"
  fi
  [ "$dry" -eq 1 ] || write_rules "$1"
}

# Inspect installed files only. Never run a host CLI, Git or a plugin here.
check_files() {
  local host="$1" dir="$2" instructions="" base="" root version candidate bad=0
  case "$host" in
    codex) instructions="${CODEX_HOME:-$HOME/.codex}/AGENTS.md" ;;
    droid) instructions="$HOME/.factory/AGENTS.md" ;;
    opencode) instructions="${XDG_CONFIG_HOME:-$HOME/.config}/opencode/AGENTS.md" ;;
  esac
  case "$host" in
    cursor|opencode) base="$CLONE" ;;
    gemini) base="$HOME/.gemini/extensions/mstack" ;;
    antigravity) base="$HOME/.gemini/config/plugins/mstack" ;;
    *)
      case "$host" in
        claude) root="${CLAUDE_CONFIG_DIR:-$HOME/.claude}" ;;
        codex) root="${CODEX_HOME:-$HOME/.codex}" ;;
        droid) root="$HOME/.factory" ;;
      esac
      for candidate in "$root"/plugins/cache/mstack/mstack/* "$root"/plugins/cache/mstack-*/mstack-*/*; do
        [ -d "$candidate/skills/mstack" ] || continue
        if [ -z "$base" ]; then
          base="$candidate"
        elif [ "$host" = droid ]; then
          if [ "$candidate" -nt "$base" ]; then base="$candidate"; fi
        elif [ "$(printf '%s\n' "${base##*/}" "${candidate##*/}" | sort -t. -k1,1n -k2,2n -k3,3n | tail -1)" = "${candidate##*/}" ]; then
          base="$candidate"
        fi
      done
      if [ -z "$base" ]; then echo "    no mstack cache under $root"; return 1; fi
      ;;
  esac
  if [ -z "$dir" ]; then dir="$base/skills"; fi
  version=unknown
  if [ -f "$base/.codex-plugin/plugin.json" ]; then
    version=$(sed -n 's/^[[:space:]]*"version":[[:space:]]*"\([^"]*\)".*/\1/p' "$base/.codex-plugin/plugin.json")
  fi
  echo "    files: $dir (version $version)"
  validate_skills "$dir" || bad=1
  if [ "$rules" -eq 1 ] && ! validate_rules "$dir/mstack/RULES.md"; then
    bad=1
  elif [ -n "$instructions" ] && [ "$rules" -eq 1 ]; then
    if [ ! -f "$instructions" ] || ! (set -o pipefail; render_rules "$instructions" "$dir/mstack/RULES.md" | cmp -s - "$instructions"); then
      echo "    missing, invalid or outdated rules: $instructions" >&2
      bad=1
    fi
  fi
  return "$bad"
}

try() { # try <tool> <detected: 0|1> <function> [args]
  tool="$1"; found="$2"; shift 2
  wanted "$tool" || return 0
  if [ "$found" -ne 0 ]; then skipped_list="$skipped_list $tool"; return 0; fi
  echo "$tool"
  if [ "$check" -eq 1 ]; then
    check_files "$tool" "${2:-}"
  else
    "$@"
  fi
  report "$tool" $?
}

detect() { has "$1"; echo $?; }
detect_dir() { [ -d "$1" ]; echo $?; }

try claude "$(detect claude)" do_claude
try codex "$(detect codex)" do_codex
try droid "$(detect droid)" do_droid
try gemini "$(detect gemini)" do_gemini
try antigravity "$(detect agy)" do_antigravity
try cursor "$(detect_dir "$HOME/.cursor")" do_folder "$HOME/.cursor/skills"
do_opencode() {
  do_folder "$1" && set_rules "${XDG_CONFIG_HOME:-$HOME/.config}/opencode/AGENTS.md"
}
try opencode "$(detect opencode)" do_opencode "${XDG_CONFIG_HOME:-$HOME/.config}/opencode/skills"

echo
verb="installed"; [ "$check" -eq 1 ] && verb="files checked"; [ "$uninstall" -eq 1 ] && verb="removed"; [ "$dry" -eq 1 ] && verb="would be $verb"
[ -n "$done_list" ] && echo "mstack $verb in:$done_list"
[ -n "$failed_list" ] && echo "finished with problems in:$failed_list"
[ -n "$kept_list" ] && echo "left alone, because a skill with the same name was already there:$kept_list"
[ -n "$skipped_list" ] && echo "not found on this machine:$skipped_list"
if [ -z "$done_list$failed_list" ]; then
  echo "No supported tool was found. Any agent that reads SKILL.md files can use the folders under skills/ of $URL."
  exit 1
fi
[ "$check" -eq 0 ] && [ "$uninstall" -eq 0 ] && [ "$dry" -eq 0 ] && [ -n "$done_list" ] && echo "Restart the tool, or open a new session, to load the skills."
[ -z "$failed_list" ]
