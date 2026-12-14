from project.task_12_4.address import Address


class Customer:
    """Low Coupling: clients don't need to know about Address."""

    def __init__(self, address: Address):
        """Create a customer."""
        self._address = address

    def city_name(self) -> str:
        """Return city of the customer."""
        return self._address.city_name()
