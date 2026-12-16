class Calculator:
    """Калькулятор с набором простых операций и проверкой типов аргументов."""

    @staticmethod
    def _check_numbers(*values):
        for value in values:
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise TypeError(f"Ожидалось число, получено: {value!r}")

    @staticmethod
    def _check_integer(value):
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError(f"Ожидалось целое число, получено: {value!r}")

    def add(self, a, b):
        self._check_numbers(a, b)
        return a + b

    def subtract(self, a, b):
        self._check_numbers(a, b)
        return a - b

    def multiply(self, a, b):
        self._check_numbers(a, b)
        return a * b

    def divide(self, a, b):
        self._check_numbers(a, b)
        if b == 0:
            raise ZeroDivisionError("Деление на ноль невозможно")
        return a / b

    def is_prime_number(self, n):
        self._check_integer(n)
        if n < 2:
            return False
        if n < 4:
            return True
        if n % 2 == 0:
            return False
        i = 3
        while i * i <= n:
            if n % i == 0:
                return False
            i += 2
        return True

    def factorial(self, n):
        self._check_integer(n)
        if n < 0:
            raise ValueError("Факториал отрицательного числа не определён")
        result = 1
        for k in range(2, n + 1):
            result *= k
        return result
