from project.task_6_4.payment_method import PaymentMethod


def cheapest(methods: list[PaymentMethod], amount: float) -> PaymentMethod:
    """Return the method with the lowest commission."""
    return min(methods, key=lambda method: method.pay(amount)[1])
