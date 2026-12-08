from functools import total_ordering

SECONDS_IN_MINUTE = 60
SECONDS_IN_HOUR = 3600


@total_ordering
class Time:
    """Duration in hours, minutes and seconds."""

    def __init__(self, hours: int = 0, minutes: int = 0, seconds: int = 0):
        if hours < 0 or minutes < 0 or seconds < 0:
            raise ValueError("Time can't be negative.")

        self._total = (hours * SECONDS_IN_HOUR
                       + minutes * SECONDS_IN_MINUTE + seconds)

    @property
    def hours(self) -> int:
        return self._total // SECONDS_IN_HOUR

    @property
    def minutes(self) -> int:
        return self._total % SECONDS_IN_HOUR // SECONDS_IN_MINUTE

    @property
    def seconds(self) -> int:
        return self._total % SECONDS_IN_MINUTE

    def __add__(self, other):
        if not isinstance(other, Time):
            return NotImplemented

        return Time(seconds=self._total + other._total)

    def __sub__(self, other):
        if not isinstance(other, Time):
            return NotImplemented

        return Time(seconds=max(self._total - other._total, 0))

    def __eq__(self, other):
        if not isinstance(other, Time):
            return NotImplemented

        return self._total == other._total

    def __lt__(self, other):
        if not isinstance(other, Time):
            return NotImplemented

        return self._total < other._total

    def __hash__(self):
        return hash(self._total)

    def __str__(self):
        return f"{self.hours:02d}:{self.minutes:02d}:{self.seconds:02d}"

    def __repr__(self):
        return f"Time({self.hours}, {self.minutes}, {self.seconds})"
