#!/usr/bin/env bash
# Installs mstack in every supported coding agent found on this machine.
#
#   curl -fsSL https://raw.githubusercontent.com/MauroProto/mstack/main/install.sh | bash
#
# Options (after `bash -s --` when piped):
#   --only a,b     install only in these tools: claude, codex, droid, gemini, antigravity, cursor, opencode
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
uninstall=0
rules=1
while [ $# -gt 0 ]; do
  case "$1" in
    --only) only=",$2,"; shift 2 ;;
    --only=*) only=",${1#--only=},"; shift ;;
    --dry-run) dry=1; shift ;;
    --uninstall) uninstall=1; shift ;;
    --no-rules) rules=0; shift ;;
    -h|--help) sed -n '2,12p' "$0" 2>/dev/null | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) echo "unknown option: $1" >&2; exit 2 ;;
  esac
done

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
    run claude plugin uninstall mstack@mstack
    run claude plugin marketplace remove mstack
    return 0
  fi
  # add and install also exit 0 when mstack is already there, so the update always runs after them
  run claude plugin marketplace add "$REPO" || true
  run claude plugin marketplace update mstack &&
    run claude plugin install mstack@mstack &&
    run claude plugin update mstack@mstack
}

do_codex() {
  if [ "$uninstall" -eq 1 ]; then
    run codex plugin remove mstack@mstack
    run codex plugin marketplace remove mstack
    set_rules "${CODEX_HOME:-$HOME/.codex}/AGENTS.md"
    return 0
  fi
  run codex plugin marketplace add "$REPO" || true # exits 0 when the marketplace is already there
  run codex plugin marketplace upgrade mstack &&
    run codex plugin add mstack@mstack &&
    set_rules "${CODEX_HOME:-$HOME/.codex}/AGENTS.md"
}

do_droid() {
  if [ "$uninstall" -eq 1 ]; then
    run droid plugin uninstall mstack@mstack
    set_rules "$HOME/.factory/AGENTS.md"
    return 0
  fi
  run droid plugin marketplace add "$URL" || true
  { run droid plugin install mstack@mstack || run droid plugin update mstack@mstack; } && set_rules "$HOME/.factory/AGENTS.md"
}

do_gemini() {
  if [ "$uninstall" -eq 1 ]; then
    run gemini extensions uninstall mstack
    return 0
  fi
  run gemini extensions install "$URL" --consent --auto-update || run_yes gemini extensions update mstack
}

do_antigravity() {
  if [ "$uninstall" -eq 1 ]; then
    run agy plugin uninstall mstack
    return 0
  fi
  run agy plugin install "$URL"
}

# Tools that read a folder of skills ------------------------------------------

clone() {
  [ "$cloned" -eq 1 ] && return 0
  cloned=1
  if [ -d "$CLONE/.git" ]; then
    run git -C "$CLONE" pull --ff-only
  else
    run git clone --depth 1 "$URL" "$CLONE"
  fi
}

# link_skills <skills dir>: one symlink per skill. Never replaces a folder that is not ours.
link_skills() {
  dir="$1"
  [ "$dry" -eq 1 ] || mkdir -p "$dir"
  for name in $SKILLS; do
    target="$dir/$name"
    if [ -L "$target" ]; then
      case "$(readlink "$target")" in
        "$CLONE"/*) [ "$dry" -eq 1 ] || rm "$target" ;;
        *) echo "    kept $target: it links somewhere else"; kept_list="$kept_list $target"; continue ;;
      esac
    elif [ -e "$target" ]; then
      echo "    kept $target: a skill with that name is already there"
      kept_list="$kept_list $target"
      continue
    fi
    [ "$uninstall" -eq 1 ] && continue
    echo "    ln -s $CLONE/skills/$name $target"
    [ "$dry" -eq 1 ] || ln -s "$CLONE/skills/$name" "$target"
  done
  return 0
}

do_folder() { # do_folder <skills dir>
  if [ "$uninstall" -eq 0 ]; then clone || return 1; fi
  link_skills "$1"
}

# Tools that load skills only by their description: the base rules and the table that says
# which skill to open go into the tool's global instructions file, between two markers.
# set_rules <file>: replaces our block, leaves the rest of the file alone.
START="<!-- mstack:start -->"
END="<!-- mstack:end -->"
set_rules() {
  file="$1"
  [ "$rules" -eq 1 ] || return 0
  if [ "$uninstall" -eq 1 ]; then
    [ -f "$file" ] && grep -q "$START" "$file" || return 0
    echo "    remove the mstack block from $file"
  else
    clone || return 1
    echo "    write the mstack rules to $file (between $START and $END)"
  fi
  [ "$dry" -eq 1 ] && return 0
  mkdir -p "$(dirname "$file")"
  tmp="$file.mstack.$$"
  if [ -f "$file" ]; then
    awk -v s="$START" -v e="$END" '$0==s{skip=1} !skip{if($0==""){blank++}else{while(blank>0){print "";blank--};print}} $0==e{skip=0}' "$file" > "$tmp"
  else
    : > "$tmp"
  fi
  if [ "$uninstall" -eq 0 ]; then
    { [ -s "$tmp" ] && echo; echo "$START"; cat "$CLONE/skills/mstack/RULES.md"; echo "$END"; } >> "$tmp"
  fi
  if [ -s "$tmp" ]; then mv "$tmp" "$file"; else rm -f "$tmp" "$file"; fi
}

# -----------------------------------------------------------------------------

try() { # try <tool> <detected: 0|1> <function> [args]
  tool="$1"; found="$2"; shift 2
  wanted "$tool" || return 0
  if [ "$found" -ne 0 ]; then skipped_list="$skipped_list $tool"; return 0; fi
  echo "$tool"
  "$@"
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
  do_folder "${XDG_CONFIG_HOME:-$HOME/.config}/opencode/skills" && set_rules "${XDG_CONFIG_HOME:-$HOME/.config}/opencode/AGENTS.md"
}
try opencode "$(detect opencode)" do_opencode

echo
verb="installed"; [ "$uninstall" -eq 1 ] && verb="removed"; [ "$dry" -eq 1 ] && verb="would be $verb"
[ -n "$done_list" ] && echo "mstack $verb in:$done_list"
[ -n "$failed_list" ] && echo "finished with problems in:$failed_list (run the commands above by hand to see the error)"
[ -n "$kept_list" ] && echo "left alone, because a skill with the same name was already there:$kept_list"
[ -n "$skipped_list" ] && echo "not found on this machine:$skipped_list"
if [ -z "$done_list$failed_list" ]; then
  echo "No supported tool was found. Any agent that reads SKILL.md files can use the folders under skills/ of $URL."
  exit 1
fi
[ "$uninstall" -eq 0 ] && [ "$dry" -eq 0 ] && [ -n "$done_list" ] && echo "Restart the tool, or open a new session, to load the skills."
[ -z "$failed_list" ]
