class Matrix:
    """Immutable matrix of numbers."""

    def __init__(self, rows: list[list[float]]):
        if not rows or not rows[0]:
            raise ValueError("Matrix can't be empty.")

        if any(len(row) != len(rows[0]) for row in rows):
            raise ValueError("Rows must have the same length.")

        self._rows = tuple(tuple(row) for row in rows)

    @property
    def size(self) -> tuple[int, int]:
        return len(self._rows), len(self._rows[0])

    def __add__(self, other):
        if not isinstance(other, Matrix):
            return NotImplemented

        if self.size != other.size:
            raise ValueError("Matrices must have the same size.")

        return Matrix([[a + b for a, b in zip(first, second)]
                       for first, second in zip(self._rows, other._rows)])

    def __mul__(self, other):
        if isinstance(other, (int, float)):
            return Matrix([[item * other for item in row]
                           for row in self._rows])

        if isinstance(other, Matrix):
            return self._multiply(other)

        return NotImplemented

    def __rmul__(self, number):
        if not isinstance(number, (int, float)):
            return NotImplemented

        return self * number

    def __getitem__(self, position: tuple[int, int]) -> float:
        row, column = position

        return self._rows[row][column]

    def __eq__(self, other):
        if not isinstance(other, Matrix):
            return NotImplemented

        return self._rows == other._rows

    def __str__(self):
        return "\n".join(" ".join(map(str, row)) for row in self._rows)

    def __repr__(self):
        return f"Matrix({[list(row) for row in self._rows]})"

    def _multiply(self, other: "Matrix") -> "Matrix":
        if self.size[1] != other.size[0]:
            raise ValueError("Sizes don't allow multiplication.")

        columns = list(zip(*other._rows))

        return Matrix([[sum(a * b for a, b in zip(row, column))
                        for column in columns] for row in self._rows])
