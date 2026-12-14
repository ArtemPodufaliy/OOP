class BookingError(Exception):
    """Protected Variations: one error type for every booking failure."""

    def __init__(self, message: str):
        """Remember the reason of a failure."""
        super().__init__(message)
        self.message = message
