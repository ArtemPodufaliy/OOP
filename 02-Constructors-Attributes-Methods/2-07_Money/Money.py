
"""Клас для роботи з грошима."""

from decimal import Decimal, ROUND_HALF_UP


class Money:
    """Зберігає грошову суму в копійках."""

    def __init__(self, kopiyky=0):
        """Створює грошову суму."""
        if isinstance(kopiyky, bool) or not isinstance(kopiyky, int):
            raise ValueError("Копійки повинні бути цілим числом")

        self.kopiyky = kopiyky

    @classmethod
    def from_float(cls, x):
        """Створює суму з числа."""
        if isinstance(x, bool) or not isinstance(x, (int, float)):
            raise ValueError("Сума повинна бути числом")

        amount = Decimal(str(x))
        kopiyky = int(
            (amount * 100).quantize(
                Decimal("1"), rounding=ROUND_HALF_UP
            )
        )

        return cls(kopiyky)

    @classmethod
    def from_string(cls, value):
        """Створює суму з рядка."""
        if not isinstance(value, str):
            raise ValueError("Потрібен текстовий рядок")

        try:
            amount = Decimal(value)

            if not amount.is_finite() or amount.as_tuple().exponent < -2:
                raise ValueError("Некоректна сума")

            kopiyky = amount * 100

            if kopiyky != kopiyky.to_integral_value():
                raise ValueError("Некоректна сума")

            return cls(int(kopiyky))

        except Exception as error:
            raise ValueError("Некоректний формат суми") from error

    def to_float(self):
        """Повертає суму у гривнях."""
        return self.kopiyky / 100

    def __str__(self):
        """Повертає суму у форматі 12.50 грн."""
        sign = "-" if self.kopiyky < 0 else ""
        amount = abs(self.kopiyky)

        return f"{sign}{amount // 100}.{amount % 100:02d} грн"


if __name__ == "__main__":
    money1 = Money(1250)
    money2 = Money.from_float(25.50)
    money3 = Money.from_string("12.50")

    print(money1)
    print(money2)
    print(money3)

    print("У гривнях:", money3.to_float())

