import unittest
from solution import evaluate

class TestExpressionEvaluator(unittest.TestCase):

    def test_basic_operations(self):
        self.assertEqual(evaluate("1+2"), 3.0)
        self.assertEqual(evaluate("10-3"), 7.0)
        self.assertEqual(evaluate("4*5"), 20.0)
        self.assertEqual(evaluate("20/5"), 4.0)

    def test_precedence_and_parentheses(self):
        self.assertEqual(evaluate("2+3*4"), 14.0)
        self.assertEqual(evaluate("(2+3)*4"), 20.0)
        self.assertEqual(evaluate("10-2*3+4/2"), 6.0)
        self.assertEqual(evaluate("((2+3)*2)"), 10.0)

    def test_unary_minus(self):
        self.assertEqual(evaluate("-5+3"), -2.0)
        self.assertEqual(evaluate("3--2"), 5.0)
        self.assertEqual(evaluate("-(3+4)"), -7.0)
        self.assertEqual(evaluate("-2*-3"), 6.0)

    def test_decimals_and_whitespace(self):
        self.assertEqual(evaluate(" 1.5 + 2.5 "), 4.0)
        self.assertEqual(evaluate("2.5 * 2"), 5.0)
        self.assertEqual(evaluate("1.2 / 0.5"), 2.4)

    def test_errors(self):
        with self.assertRaises(ZeroDivisionError):
            evaluate("1/0")
        with self.assertRaises(ValueError):
            evaluate("")
        with self.assertRaises(ValueError):
            evaluate("1+")
        with self.assertRaises(ValueError):
            evaluate("2**3")
        with self.assertRaises(ValueError):
            evaluate("(1+2")
        with self.assertRaises(ValueError):
            evaluate("1+2)")
        with self.assertRaises(ValueError):
            evaluate("1+2a")

if __name__ == '__main__':
    unittest.main()
