import unittest
from solution import parse_config


class ParseConfigTest(unittest.TestCase):

    def test_empty_and_comments(self):
        self.assertEqual(parse_config(""), {})
        self.assertEqual(
            parse_config("# comment\n\n  \n# another\na=1\n"),
            {"a": "1"}
        )

    def test_basic_key_values_and_bare_values(self):
        cfg = parse_config("name = Alice\nage=30\nname = Bob\n")
        self.assertEqual(cfg, {"name": "Bob", "age": "30"})
        cfg2 = parse_config("empty=\nurl = http://example.com/#/path?a=b\n")
        self.assertEqual(cfg2, {"empty": "", "url": "http://example.com/#/path?a=b"})

    def test_quoted_values_and_escapes(self):
        cfg = parse_config(r"""
single = 'hello world'
double = "say \"hi\""
path = "C:\\new"
quote_in_single = 'He said "hello"'
""")
        self.assertEqual(cfg["single"], "hello world")
        self.assertEqual(cfg["double"], 'say "hi"')
        self.assertEqual(cfg["path"], "C:\\new")
        self.assertEqual(cfg["quote_in_single"], 'He said "hello"')
        self.assertEqual(parse_config("empty_single = ''\n"), {"empty_single": ""})
        self.assertEqual(parse_config("empty_double = \"\"\n"), {"empty_double": ""})

    def test_invalid_syntax_raises(self):
        with self.assertRaises(ValueError):
            parse_config("no equals here\n")
        with self.assertRaises(ValueError):
            parse_config("1abc = value\n")
        with self.assertRaises(ValueError):
            parse_config("a = \"unterminated\n")
        with self.assertRaises(ValueError):
            parse_config("a = \"ok\" trailing\n")

    def test_line_numbers_in_errors(self):
        try:
            parse_config("ok=1\nbad line\n")
        except ValueError as exc:
            self.assertIn("line 2", str(exc))
        else:
            self.fail("ValueError not raised")


if __name__ == "__main__":
    unittest.main()
