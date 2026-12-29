import unittest

from src.utils.calculate import calculate


class CalculateTest(unittest.TestCase):
    def test_maths(self):
        for text, expected in {"8": 8, " 5+3": 8, "4*2": 8, "(20-4)/2": 8, "2**3": 8, "-1+9": 8, "17//2": 8, "8.5": 8}.items():
            self.assertEqual(calculate(text), expected, text)

    def test_everything_else_is_ignored(self):
        for text in [
            "", "hello", "1/0", "'a'*9", "True", "(-8)**0.5", "1e999", "9**9**9", "(9**100)**100",
            "__import__('os').getcwd()", "().__class__", "[1][0]", "-" * 3900 + "1", "(" * 3000,
        ]:
            self.assertIsNone(calculate(text), text[:40])


if __name__ == "__main__":
    unittest.main()
