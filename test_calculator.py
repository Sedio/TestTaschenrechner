import unittest

from calculator import calculate, divide, multiply


class TestMultiply(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(multiply(3, 4), 12)

    def test_zero(self):
        self.assertEqual(multiply(5, 0), 0)
        self.assertEqual(multiply(0, 5), 0)

    def test_negative(self):
        self.assertEqual(multiply(-3, 4), -12)
        self.assertEqual(multiply(-3, -4), 12)

    def test_float(self):
        self.assertAlmostEqual(multiply(0.1, 3), 0.3)


class TestDivide(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(divide(12, 4), 3)

    def test_zero_numerator(self):
        self.assertEqual(divide(0, 5), 0)

    def test_negative(self):
        self.assertEqual(divide(-12, 4), -3)
        self.assertEqual(divide(-12, -4), 3)

    def test_float(self):
        self.assertAlmostEqual(divide(1, 3), 0.3333333333)
        self.assertEqual(divide(7, 2), 3.5)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(1, 0)
        with self.assertRaises(ValueError):
            divide(1, 0.0)


class TestCalculate(unittest.TestCase):
    def test_operators(self):
        self.assertEqual(calculate(6, "*", 7), 42)
        self.assertEqual(calculate(8, "/", 2), 4)

    def test_unknown_operator(self):
        with self.assertRaises(ValueError):
            calculate(1, "+", 2)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            calculate(1, "/", 0)


if __name__ == "__main__":
    unittest.main()
