import unittest

from calculator import Calculator


class CalculatorTestCase(unittest.TestCase):
    """Базовый класс: перед каждым тестом создаётся новый калькулятор."""

    def setUp(self):
        self.calc = Calculator()


class TestAdd(CalculatorTestCase):
    def test_add_parametrized(self):
        cases = [
            (2, 3, 5),            # положительные целые
            (-2, -3, -5),         # отрицательные
            (-5, 5, 0),           # результат ноль
            (0, 0, 0),            # нулевые значения
            (10**12, 1, 10**12 + 1),  # большое число
        ]
        for a, b, expected in cases:
            with self.subTest(a=a, b=b):
                self.assertEqual(self.calc.add(a, b), expected)

    def test_add_floats(self):
        self.assertAlmostEqual(self.calc.add(0.1, 0.2), 0.3)

    def test_add_invalid_type(self):
        for a, b in [("2", 3), (2, None), (True, 1), ([1], 2)]:
            with self.subTest(a=a, b=b):
                with self.assertRaises(TypeError):
                    self.calc.add(a, b)


class TestSubtract(CalculatorTestCase):
    def test_subtract_parametrized(self):
        cases = [(5, 3, 2), (3, 5, -2), (0, 0, 0), (-4, -4, 0), (-1, 1, -2)]
        for a, b, expected in cases:
            with self.subTest(a=a, b=b):
                self.assertEqual(self.calc.subtract(a, b), expected)

    def test_subtract_invalid_type(self):
        with self.assertRaises(TypeError):
            self.calc.subtract("5", 1)


class TestMultiply(CalculatorTestCase):
    def test_multiply_parametrized(self):
        cases = [(3, 4, 12), (-3, 4, -12), (-3, -4, 12), (0, 100, 0), (1, 7, 7)]
        for a, b, expected in cases:
            with self.subTest(a=a, b=b):
                self.assertEqual(self.calc.multiply(a, b), expected)

    def test_multiply_floats(self):
        self.assertAlmostEqual(self.calc.multiply(1.5, 2.5), 3.75)

    def test_multiply_invalid_type(self):
        with self.assertRaises(TypeError):
            self.calc.multiply(2, "3")


class TestDivide(CalculatorTestCase):
    def test_divide_parametrized(self):
        cases = [(10, 2, 5), (7, 2, 3.5), (-9, 3, -3), (9, -3, -3), (0, 5, 0), (1, 4, 0.25)]
        for a, b, expected in cases:
            with self.subTest(a=a, b=b):
                self.assertEqual(self.calc.divide(a, b), expected)

    def test_divide_by_zero_raises(self):
        with self.assertRaises(ZeroDivisionError):
            self.calc.divide(5, 0)

    def test_divide_by_zero_message(self):
        with self.assertRaisesRegex(ZeroDivisionError, "Деление на ноль"):
            self.calc.divide(5, 0.0)

    def test_divide_zero_by_zero_raises(self):
        with self.assertRaises(ZeroDivisionError):
            self.calc.divide(0, 0)

    def test_divide_invalid_type(self):
        with self.assertRaises(TypeError):
            self.calc.divide("10", 2)


class TestIsPrimeNumber(CalculatorTestCase):
    def test_primes(self):
        for n in [2, 3, 5, 7, 11, 13, 97, 7919]:
            with self.subTest(n=n):
                self.assertTrue(self.calc.is_prime_number(n))

    def test_composites(self):
        for n in [4, 6, 9, 15, 25, 49, 100, 7921]:  # 7921 = 89 * 89
            with self.subTest(n=n):
                self.assertFalse(self.calc.is_prime_number(n))

    def test_less_than_two_is_not_prime(self):
        for n in [1, 0, -1, -7]:
            with self.subTest(n=n):
                self.assertFalse(self.calc.is_prime_number(n))

    def test_invalid_type(self):
        for n in [2.5, "7", None, True]:
            with self.subTest(n=n):
                with self.assertRaises(TypeError):
                    self.calc.is_prime_number(n)


class TestFactorial(CalculatorTestCase):
    def test_factorial_parametrized(self):
        cases = [(0, 1), (1, 1), (2, 2), (3, 6), (5, 120), (10, 3628800)]
        for n, expected in cases:
            with self.subTest(n=n):
                self.assertEqual(self.calc.factorial(n), expected)

    def test_factorial_negative_raises(self):
        with self.assertRaises(ValueError):
            self.calc.factorial(-1)

    def test_factorial_invalid_type(self):
        with self.assertRaises(TypeError):
            self.calc.factorial(2.5)


if __name__ == "__main__":
    unittest.main()
