#!/usr/bin/env python3
"""Report or remove invisible characters in UTF-8 text.

    invisible_chars.py FILE...            report; exit 1 if anything would be removed
    invisible_chars.py --fix FILE...      remove in place
    invisible_chars.py --fix - < in > out read stdin, write the cleaned text to stdout

Standard library only. No network access.

Spaces are never touched, non-breaking spaces included. A joiner or a variation
selector stays when it is part of an emoji or sits inside a non-Latin word.
Direction controls are reported and stay unless --strip-bidi is given.

The character lists and the keep-in-context rules are adapted from
clean-user-facing-text (guillaumemeyer/watermarks-remover), MIT License,
Copyright (c) 2026 Guillaume Meyer and contributors. See ../THIRD_PARTY.md.
"""
from __future__ import annotations

import argparse
import os
import sys
import tempfile
import unicodedata
from collections import Counter
from pathlib import Path

REMOVE = "remove"
KEEP_BIDI = "keep"

ALWAYS_REMOVE = frozenset(
    [0x00AD, 0x180E, 0x200B, 0x2060, 0xFEFF, 0xE0001]
    + list(range(0x2061, 0x2065))  # invisible math operators
    + list(range(0x206A, 0x2070))  # deprecated format controls
    + list(range(0xFFF9, 0xFFFC))  # interlinear annotation
    + list(range(0xFDD0, 0xFDF0))  # noncharacters
)
BIDI = frozenset([0x061C, 0x200E, 0x200F] + list(range(0x202A, 0x202F)) + list(range(0x2066, 0x206A)))
JOINERS = frozenset([0x200C, 0x200D])
EMOJI_SELECTORS = frozenset([0xFE0E, 0xFE0F])
HANGUL_FILLERS = frozenset([0x115F, 0x1160, 0x3164, 0xFFA0])
TAGS = range(0xE0020, 0xE0080)
TAG_END = 0xE007F
FLAG_BASE = 0x1F3F4
KEYCAP = 0x20E3
KEYCAP_BASES = "0123456789#*"


def _category(ch: str | None) -> str:
    return unicodedata.category(ch) if ch else "Cn"


def _joinable(ch: str | None) -> bool:
    """A letter, a mark, or a symbol outside ASCII: what a joiner can legitimately join."""
    if ch is None or ord(ch) < 0x80:
        return False
    cat = _category(ch)
    return cat[0] in "LM" or cat in ("So", "Sk")


def _is_hangul(ch: str | None) -> bool:
    if ch is None:
        return False
    cp = ord(ch)
    return 0x1100 <= cp <= 0x11FF or 0x3130 <= cp <= 0x318F or 0xAC00 <= cp <= 0xD7AF or 0xFFA1 <= cp <= 0xFFDC


def _flag_tag_indices(text: str) -> set[int]:
    """Indices of tag characters that belong to a flag: a black flag, tags, then the end tag."""
    valid: set[int] = set()
    i = 0
    while i < len(text):
        if ord(text[i]) == FLAG_BASE:
            j = i + 1
            while j < len(text) and ord(text[j]) in TAGS and ord(text[j]) != TAG_END:
                j += 1
            if j > i + 1 and j < len(text) and ord(text[j]) == TAG_END:
                valid.update(range(i + 1, j + 1))
                i = j
        i += 1
    return valid


def _decide(text: str, i: int, prev_kept: str | None, flag_tags: set[int], strip_bidi: bool) -> str | None:
    """REMOVE, KEEP_BIDI, or None for a character that is left alone and not reported."""
    ch = text[i]
    cp = ord(ch)
    nxt = text[i + 1] if i + 1 < len(text) else None
    if cp < 0xAD:
        return None
    if cp in BIDI:
        return REMOVE if strip_bidi else KEEP_BIDI
    if cp == 0xFEFF and i == 0:
        return None  # a byte order mark at the start of a file
    if cp in ALWAYS_REMOVE or (cp & 0xFFFE) == 0xFFFE:
        return REMOVE
    if cp in JOINERS:
        return None if _joinable(prev_kept) and _joinable(nxt) else REMOVE
    if cp in EMOJI_SELECTORS:
        if prev_kept is not None and ord(prev_kept) >= 0x80 and _category(prev_kept)[0] not in "ZC":
            return None
        if prev_kept is not None and prev_kept in KEYCAP_BASES and nxt is not None and ord(nxt) == KEYCAP:
            return None
        return REMOVE
    if 0xFE00 <= cp <= 0xFE0D:
        keep = prev_kept is not None and ord(prev_kept) >= 0x80 and _category(prev_kept)[0] in "LS"
        return None if keep else REMOVE
    if 0xE0100 <= cp <= 0xE01EF:
        keep = prev_kept is not None and ord(prev_kept) >= 0x80 and _category(prev_kept) == "Lo"
        return None if keep else REMOVE
    if cp in TAGS:
        return None if i in flag_tags else REMOVE
    if cp in HANGUL_FILLERS:
        return None if _is_hangul(prev_kept) or _is_hangul(nxt) else REMOVE
    return None


def scan(text: str, strip_bidi: bool = False) -> tuple[str, list[tuple[int, str]]]:
    """Return the cleaned text and one (index, action) pair per reported character."""
    flag_tags = _flag_tag_indices(text)
    out: list[str] = []
    found: list[tuple[int, str]] = []
    prev_kept: str | None = None
    for i, ch in enumerate(text):
        action = _decide(text, i, prev_kept, flag_tags, strip_bidi)
        if action is not None:
            found.append((i, action))
        if action != REMOVE:
            out.append(ch)
            prev_kept = ch
    return "".join(out), found


def _report(label: str, text: str, found: list[tuple[int, str]]) -> str:
    counts: Counter[tuple[str, str]] = Counter()
    first: dict[tuple[str, str], int] = {}
    for i, action in found:
        key = (text[i], action)
        counts[key] += 1
        first.setdefault(key, i)
    removed = sum(n for (_, action), n in counts.items() if action == REMOVE)
    kept = sum(n for (_, action), n in counts.items() if action == KEEP_BIDI)
    lines = [f"{label}: {removed} to remove, {kept} direction controls kept"]
    for (ch, action), n in sorted(counts.items(), key=lambda item: first[item[0]]):
        i = first[(ch, action)]
        line = text.count("\n", 0, i) + 1
        col = i - text.rfind("\n", 0, i)
        name = unicodedata.name(ch, "unnamed")
        note = "remove" if action == REMOVE else "keep (--strip-bidi removes it)"
        lines.append(f"  U+{ord(ch):04X} {name}  x{n}  {note}  first at line {line}, column {col}")
    return "\n".join(lines)


class InputError(Exception):
    pass


def _decode(data: bytes, label: str) -> str:
    if b"\0" in data:
        raise InputError(f"{label}: looks binary (contains a NUL byte); left untouched")
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError as error:
        raise InputError(f"{label}: not valid UTF-8 at byte {error.start}; left untouched") from None


def _replace_file(path: Path, data: bytes) -> None:
    handle, temp_name = tempfile.mkstemp(dir=path.parent, prefix=path.name + ".", suffix=".tmp")
    try:
        with os.fdopen(handle, "wb") as temp:
            temp.write(data)
        os.chmod(temp_name, path.stat().st_mode & 0o7777)
        os.replace(temp_name, path)
    except BaseException:
        if os.path.exists(temp_name):
            os.unlink(temp_name)
        raise


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Report or remove invisible characters in UTF-8 text.")
    parser.add_argument("paths", nargs="+", metavar="FILE", help="a text file, or - for stdin")
    parser.add_argument("--fix", action="store_true", help="remove the characters (in place; stdin goes to stdout)")
    parser.add_argument("--strip-bidi", action="store_true", help="also remove direction controls")
    args = parser.parse_args(argv)

    pending = False
    failed = False
    for name in args.paths:
        from_stdin = name == "-"
        label = "stdin" if from_stdin else name
        try:
            data = sys.stdin.buffer.read() if from_stdin else Path(name).read_bytes()
            text = _decode(data, label)
        except (OSError, InputError) as error:
            print(error, file=sys.stderr)
            failed = True
            continue
        cleaned, found = scan(text, strip_bidi=args.strip_bidi)
        if found:
            print(_report(label, text, found), file=sys.stderr if from_stdin and args.fix else sys.stdout)
        if args.fix:
            if from_stdin:
                sys.stdout.buffer.write(cleaned.encode("utf-8"))
            elif cleaned != text:
                _replace_file(Path(name), cleaned.encode("utf-8"))
        elif cleaned != text:
            pending = True
    if failed:
        return 2
    return 1 if pending else 0


if __name__ == "__main__":
    raise SystemExit(main())
