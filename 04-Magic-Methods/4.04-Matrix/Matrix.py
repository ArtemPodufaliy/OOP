
"""Клас для роботи з матрицями."""


class Matrix:
    """Зберігає матрицю у вигляді списку рядків."""

    def __init__(self, data):
        if not isinstance(data, (list, tuple)) or len(data) == 0:
            raise ValueError("Матриця не може бути порожньою")

        if not all(isinstance(row, (list, tuple)) for row in data):
            raise ValueError("Рядки матриці повинні бути списками")

        # У кожному рядку має бути однакова кількість елементів
        columns = len(data[0])

        if columns == 0 or any(len(row) != columns for row in data):
            raise ValueError("Некоректний розмір матриці")

        for row in data:
            for value in row:
                if not isinstance(value, (int, float)) or isinstance(value, bool):
                    raise ValueError("Елементи матриці повинні бути числами")

        self.data = [list(row) for row in data]

    def __str__(self):
        return "\n".join(str(row) for row in self.data)

    def __repr__(self):
        return f"Matrix({self.data!r})"

    def __getitem__(self, index):
        # Підтримуємо m[i][j] та m[i, j]
        if isinstance(index, tuple):
            if len(index) != 2:
                raise IndexError("Потрібно вказати два індекси")
            row, column = index
            return self.data[row][column]

        return tuple(self.data[index])

    def __add__(self, other):
        if not isinstance(other, Matrix):
            return NotImplemented

        if len(self.data) != len(other.data):
            raise ValueError("Розміри матриць не збігаються")

        if len(self.data[0]) != len(other.data[0]):
            raise ValueError("Розміри матриць не збігаються")

        result = []

        for i in range(len(self.data)):
            row = []
            for j in range(len(self.data[0])):
                row.append(self.data[i][j] + other.data[i][j])
            result.append(row)

        return Matrix(result)

    def __mul__(self, other):
        if isinstance(other, (int, float)) and not isinstance(other, bool):
            result = [
                [value * other for value in row]
                for row in self.data
            ]
            return Matrix(result)

        if not isinstance(other, Matrix):
            return NotImplemented

        # Кількість стовпців першої матриці має дорівнювати
        # кількості рядків другої
        if len(self.data[0]) != len(other.data):
            raise ValueError("Матриці не можна перемножити")

        result = []

        for i in range(len(self.data)):
            row = []
            for j in range(len(other.data[0])):
                value = 0
                for k in range(len(other.data)):
                    value += self.data[i][k] * other.data[k][j]
                row.append(value)
            result.append(row)

        return Matrix(result)

    def __eq__(self, other):
        if not isinstance(other, Matrix):
            return NotImplemented
        return self.data == other.data


if __name__ == "__main__":
    a = Matrix([[1, 2], [3, 4]])
    b = Matrix([[5, 6], [7, 8]])

    print("Матриця A:")
    print(a)
    print("Сума:")
    print(a + b)
    print("Множення на число:")
    print(a * 2)
    print("Елемент:", a[0, 1])

