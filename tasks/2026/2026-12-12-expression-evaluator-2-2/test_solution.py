import unittest
from solution import evaluate

class TestExpressionEvaluator(unittest.TestCase):

    def test_basic_operations(self):
        self.assertAlmostEqual(evaluate("1+2"), 3.0)
        self.assertAlmostEqual(evaluate("5-3"), 2.0)
        self.assertAlmostEqual(evaluate("6*7"), 42.0)
        self.assertAlmostEqual(evaluate("8/2"), 4.0)

    def test_precedence_and_parentheses(self):
        self.assertAlmostEqual(evaluate("2+3*4"), 14.0)
        self.assertAlmostEqual(evaluate("(2+3)*4"), 20.0)
        self.assertAlmostEqual(evaluate("10-2-3"), 5.0)
        self.assertAlmostEqual(evaluate("100/(5*2)"), 10.0)

    def test_unary_minus(self):
        self.assertAlmostEqual(evaluate("-5+3"), -2.0)
        self.assertAlmostEqual(evaluate("2*-3"), -6.0)
        self.assertAlmostEqual(evaluate("-(2+3)"), -5.0)
        self.assertAlmostEqual(evaluate("3--2"), 5.0)

    def test_division_by_zero(self):
        with self.assertRaises(ValueError) as ctx:
            evaluate("1/0")
        self.assertEqual(str(ctx.exception), "division by zero")

    def test_invalid_expressions(self):
        invalid_expressions = [
            "",
            "   ",
            "1+",
            "*3",
            "(1+2",
            "1+2)",
            "1++2",
            "a+1"
        ]
        for expr in invalid_expressions:
            with self.assertRaises(ValueError) as ctx:
                evaluate(expr)
            self.assertEqual(str(ctx.exception), "invalid expression")

    def test_whitespace_handling(self):
        self.assertAlmostEqual(evaluate("  1 + 2 "), 3.0)
        self.assertAlmostEqual(evaluate("( 1 + 2 ) * 3"), 9.0)

if __name__ == '__main__':
    unittest.main()
