

"""Статичні математичні методи."""


class MathUtils:
    """Містить математичні операції."""

    @staticmethod
    def gcd(a, b):
        """Знаходить найбільший спільний дільник."""
        if any(
            isinstance(x, bool) or not isinstance(x, int)
            for x in (a, b)
        ):
            raise ValueError("Потрібні цілі числа")

        while b:
            a, b = b, a % b

        return abs(a)

    @staticmethod
    def is_prime(n):
        """Перевіряє, чи є число простим."""
        if isinstance(n, bool) or not isinstance(n, int):
            raise ValueError("Потрібне ціле число")

        if n < 2:
            return False

        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                return False

        return True

    @staticmethod
    def factorial(n):
        """Обчислює факторіал числа."""
        if isinstance(n, bool) or not isinstance(n, int) or n < 0:
            raise ValueError("Потрібне невід'ємне ціле число")

        result = 1

        for i in range(2, n + 1):
            result *= i

        return result

    @staticmethod
    def fibonacci(n):
        """Повертає n-те число Фібоначчі."""
        if isinstance(n, bool) or not isinstance(n, int) or n < 0:
            raise ValueError("Потрібне невід'ємне ціле число")

        a, b = 0, 1

        for _ in range(n):
            a, b = b, a + b

        return a


if __name__ == "__main__":
    print("НСД:", MathUtils.gcd(24, 36))
    print("Просте число:", MathUtils.is_prime(17))
    print("Факторіал:", MathUtils.factorial(5))
    print("Фібоначчі:", MathUtils.fibonacci(10))
