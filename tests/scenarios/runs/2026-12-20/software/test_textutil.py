import unittest

from textutil import slugify


class SlugifyTests(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_lowercase(self):
        self.assertEqual(slugify("ABC"), "abc")

    def test_digits_kept(self):
        self.assertEqual(slugify("Version 2 Release"), "version-2-release")

    def test_run_of_symbols_is_one_hyphen(self):
        self.assertEqual(slugify("a  --  b!!!c"), "a-b-c")

    def test_no_leading_trailing_hyphen(self):
        self.assertEqual(slugify("  --Hello, World!--  "), "hello-world")

    def test_empty_returns_empty(self):
        self.assertEqual(slugify(""), "")

    def test_all_symbols_returns_empty(self):
        self.assertEqual(slugify("!@#$%^&*()"), "")
        self.assertEqual(slugify("   "), "")

    def test_non_str_raises_typeerror(self):
        for bad in (None, 123, 1.5, b"abc", ["a"]):
            with self.subTest(bad=bad):
                with self.assertRaises(TypeError):
                    slugify(bad)

    def test_underscore_is_a_separator(self):
        self.assertEqual(slugify("snake_case__name"), "snake-case-name")

    def test_non_ascii_letters(self):
        # Contract says "letters/digits kept"; non-ASCII letters are a letter.
        self.assertEqual(slugify("Café Crème"), "café-crème")


if __name__ == "__main__":
    unittest.main()
