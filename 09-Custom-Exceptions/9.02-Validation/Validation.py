"""Перевірка правильності даних користувача."""


class ValidationError(Exception):
    """Виняток для помилок перевірки даних."""

    def __init__(self, field, message):
        """Зберігає назву поля та опис помилки."""
        self.field = field
        self.message = message
        super().__init__(f"{field}: {message}")


def validate_user(data):
    """Перевіряє дані та зупиняється на першій помилці."""

    name = data.get("name")
    age = data.get("age")
    email = data.get("email")

    if not isinstance(name, str) or not name.strip():
        raise ValidationError("name", "Ім'я не може бути порожнім")

    if isinstance(age, bool) or not isinstance(age, int) or not 0 <= age <= 150:
        raise ValidationError("age", "Вік повинен бути від 0 до 150")

    if not isinstance(email, str) or "@" not in email:
        raise ValidationError("email", "Некоректна електронна пошта")

    return True


def collect_errors(data):
    """Збирає всі помилки, не зупиняючись на першій."""

    errors = []

    try:
        validate_user({"name": data.get("name")})
    except ValidationError as error:
        errors.append(error)

    try:
        validate_user({
            "name": data.get("name"),
            "age": data.get("age"),
            "email": "test@example.com"
        })
    except ValidationError as error:
        if error.field == "age":
            errors.append(error)

    try:
        email = data.get("email")
        if not isinstance(email, str) or "@" not in email:
            raise ValidationError("email", "Некоректна електронна пошта")
    except ValidationError as error:
        errors.append(error)

    return errors
  
