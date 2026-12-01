import unittest
from solution import parse_config

class TestParseConfig(unittest.TestCase):
    def test_basic(self):
        text = "a=1\nb = 2\nc=three"
        self.assertEqual(parse_config(text), {'a': '1', 'b': '2', 'c': 'three'})

    def test_comments_and_blanks(self):
        text = "# comment\nkey=value\n; another comment\n\nfoo=bar\n"
        self.assertEqual(parse_config(text), {'key': 'value', 'foo': 'bar'})

    def test_whitespace_trimming(self):
        text = "  spaced =  value  \n\ttab=after\n"
        self.assertEqual(parse_config(text), {'spaced': 'value', 'tab': 'after'})

    def test_value_with_equals(self):
        text = "url=http://example.com?x=1\n"
        self.assertEqual(parse_config(text), {'url': 'http://example.com?x=1'})

    def test_duplicate_last_wins(self):
        text = "key=first\nkey=second\n"
        self.assertEqual(parse_config(text), {'key': 'second'})

    def test_missing_equals(self):
        text = "key=value\ninvalid_line\n"
        with self.assertRaises(ValueError):
            parse_config(text)

if __name__ == '__main__':
    unittest.main()
