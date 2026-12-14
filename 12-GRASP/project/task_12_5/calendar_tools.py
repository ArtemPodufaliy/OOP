import calendar


class Calendar:
    """High Cohesion: answers questions about dates."""

    def is_leap(self, year: int) -> bool:
        """Check whether the year is a leap year."""
        return calendar.isleap(year)

    def days_in_month(self, year: int, month: int) -> int:
        """Return number of days in the month."""
        return calendar.monthrange(year, month)[1]
