"""Tests for skills/mstack/scripts/invisible_chars.py. Run with: python3 -B -m unittest discover -s tests"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "skills" / "mstack" / "scripts" / "invisible_chars.py"

ZWSP, ZWNJ, ZWJ, WORD_JOINER, BOM, SOFT_HYPHEN = "​", "‌", "‍", "⁠", "﻿", "­"
NBSP, NARROW_NBSP, RLM = " ", " ", "‏"
FAMILY = "\U0001F468‍\U0001F469‍\U0001F467"
HEART_ON_FIRE = "❤️‍\U0001F525"
TECHNOLOGIST = "\U0001F469\U0001F3FD‍\U0001F4BB"
KEYCAP_ONE = "1️⃣"
FLAG_ENGLAND = "\U0001F3F4\U000E0067\U000E0062\U000E0065\U000E006E\U000E0067\U000E007F"
PERSIAN = "می‌خواهم"


def run(*args, stdin=None):
    return subprocess.run([sys.executable, "-B", str(SCRIPT), *args], input=stdin, capture_output=True)


def clean(text, *flags):
    result = run("--fix", *flags, "-", stdin=text.encode("utf-8"))
    assert result.returncode == 0, result.stderr
    return result.stdout.decode("utf-8")


class Removes(unittest.TestCase):
    def test_zero_width_space_between_words(self):
        self.assertEqual(clean(f"zero{ZWSP}width"), "zerowidth")

    def test_word_joiner_and_soft_hyphen(self):
        self.assertEqual(clean(f"co{SOFT_HYPHEN}operate{WORD_JOINER}now"), "cooperatenow")

    def test_joiner_between_latin_letters(self):
        self.assertEqual(clean(f"ab{ZWJ}cd{ZWNJ}ef"), "abcdef")

    def test_byte_order_mark_in_the_middle(self):
        self.assertEqual(clean(f"one{BOM}two"), "onetwo")

    def test_variation_selector_after_a_latin_letter(self):
        self.assertEqual(clean("a️b"), "ab")

    def test_tag_characters_outside_a_flag(self):
        self.assertEqual(clean("hi\U000E0041\U000E0042!"), "hi!")

    def test_hangul_filler_used_as_a_blank(self):
        self.assertEqual(clean("name:ㅤend"), "name:end")

    def test_joiner_left_dangling_after_another_removal(self):
        self.assertEqual(clean(f"\U0001F468{ZWJ}{ZWSP}x"), "\U0001F468x")


class Keeps(unittest.TestCase):
    def assertUntouched(self, text):
        self.assertEqual(clean(text), text)
        check = run("-", stdin=text.encode("utf-8"))
        self.assertEqual(check.returncode, 0, check.stdout)

    def test_non_breaking_spaces(self):
        self.assertUntouched(f"10{NBSP}km and 50{NARROW_NBSP}%")

    def test_emoji_joined_with_zero_width_joiners(self):
        self.assertUntouched(f"{FAMILY} {HEART_ON_FIRE} {TECHNOLOGIST}")

    def test_keycap_and_flag_sequences(self):
        self.assertUntouched(f"{KEYCAP_ONE} {FLAG_ENGLAND}")

    def test_non_joiner_inside_a_persian_word(self):
        self.assertUntouched(PERSIAN)

    def test_byte_order_mark_at_the_start(self):
        self.assertUntouched(f"{BOM}first line\n")

    def test_hangul_filler_next_to_hangul(self):
        self.assertUntouched("ᄀᅠ")

    def test_plain_text_with_accents_and_emoji(self):
        self.assertUntouched("Añadí café ☕ y un cohete 🚀.\n")


class DirectionControls(unittest.TestCase):
    def test_kept_and_reported_by_default(self):
        text = f"abc{RLM}def"
        self.assertEqual(clean(text), text)
        check = run("-", stdin=text.encode("utf-8"))
        self.assertEqual(check.returncode, 0)
        self.assertIn(b"U+200F RIGHT-TO-LEFT MARK", check.stdout)

    def test_removed_on_request(self):
        self.assertEqual(clean(f"abc{RLM}def", "--strip-bidi"), "abcdef")


class Files(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        self.path = Path(self.dir.name) / "note.md"

    def test_check_reports_and_leaves_the_file_alone(self):
        original = f"line one\nline{ZWSP} two{ZWSP}\n".encode("utf-8")
        self.path.write_bytes(original)
        result = run(str(self.path))
        self.assertEqual(result.returncode, 1)
        self.assertIn(b"2 to remove", result.stdout)
        self.assertIn(b"U+200B ZERO WIDTH SPACE  x2  remove  first at line 2, column 5", result.stdout)
        self.assertEqual(self.path.read_bytes(), original)

    def test_fix_rewrites_keeps_line_endings_and_is_repeatable(self):
        self.path.write_bytes(f"one{ZWSP}\r\ntwo\r\n".encode("utf-8"))
        self.assertEqual(run("--fix", str(self.path)).returncode, 0)
        self.assertEqual(self.path.read_bytes(), b"one\r\ntwo\r\n")
        again = run("--fix", str(self.path))
        self.assertEqual((again.returncode, again.stdout), (0, b""))
        self.assertEqual(self.path.read_bytes(), b"one\r\ntwo\r\n")
        self.assertEqual(run(str(self.path)).returncode, 0)

    def test_fix_keeps_the_file_mode(self):
        self.path.write_bytes(f"x{ZWSP}\n".encode("utf-8"))
        self.path.chmod(0o640)
        run("--fix", str(self.path))
        self.assertEqual(self.path.stat().st_mode & 0o777, 0o640)
        self.assertEqual([p.name for p in Path(self.dir.name).iterdir()], ["note.md"])

    def test_refuses_text_that_is_not_utf8(self):
        original = "café".encode("latin-1")
        self.path.write_bytes(original)
        result = run("--fix", str(self.path))
        self.assertEqual(result.returncode, 2)
        self.assertIn(b"not valid UTF-8", result.stderr)
        self.assertEqual(self.path.read_bytes(), original)

    def test_refuses_binary_data(self):
        original = b"PK\x03\x04\x00\x00" + ZWSP.encode("utf-8")
        self.path.write_bytes(original)
        result = run("--fix", str(self.path))
        self.assertEqual(result.returncode, 2)
        self.assertEqual(self.path.read_bytes(), original)

    def test_one_bad_file_does_not_stop_the_others(self):
        bad = Path(self.dir.name) / "bad.bin"
        bad.write_bytes(b"\xff\xfe")
        self.path.write_bytes(f"a{ZWSP}b".encode("utf-8"))
        result = run("--fix", str(bad), str(self.path))
        self.assertEqual(result.returncode, 2)
        self.assertEqual(self.path.read_bytes(), b"ab")

    def test_missing_file(self):
        result = run(str(Path(self.dir.name) / "absent.md"))
        self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main()
