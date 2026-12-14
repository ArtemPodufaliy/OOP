class Employee:
    """Employee can be in many teams (aggregation)."""

    def __init__(self, name: str, salary: float):
        if salary < 0:
            raise ValueError("Salary can't be negative.")

        self.name = name
        self.salary = salary
        self._teams = []

    @property
    def teams(self) -> tuple:
        return tuple(self._teams)

    def join(self, team):
        """Called by Team to keep both sides of the relation."""
        if team not in self._teams:
            self._teams.append(team)

    def leave(self, team):
        """Called by Team to keep both sides of the relation."""
        if team in self._teams:
            self._teams.remove(team)
