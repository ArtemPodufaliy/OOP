class MathUtils:
    """Set of math functions."""

    @staticmethod
    def gcd(a: int, b: int) -> int:
        """Return the greatest common divisor."""
        while b != 0:
            a, b = b, a % b

        return abs(a)

    @staticmethod
    def is_prime(n: int) -> bool:
        """Check whether the number is prime."""
        if n < 2:
            return False

        for divisor in range(2, int(n ** 0.5) + 1):
            if n % divisor == 0:
                return False

        return True

    @staticmethod
    def factorial(n: int) -> int:
        """Return n!."""
        if n < 0:
            raise ValueError("Number can't be negative.")

        result = 1
        for number in range(2, n + 1):
            result *= number

        return result

    @staticmethod
    def fibonacci(n: int) -> int:
        """Return the n-th Fibonacci number, starting from 0."""
        if n < 0:
            raise ValueError("Number can't be negative.")

        current, following = 0, 1
        for _ in range(n):
            current, following = following, current + following

        return current
