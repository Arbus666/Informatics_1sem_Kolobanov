class Matrix:
    def __init__(self, rows, cols=None):
        if cols is None:
            self.data = rows
            self.rows = len(rows)
            self.cols = len(rows[0])
        else:
            self.rows = rows
            self.cols = cols
            self.data = []

            for i in range(rows):
                self.data.append([0] * cols)

    def show(self):
        for row in self.data:
            print(row)

    def get(self, i, j):
        return self.data[i][j]

    def set(self, i, j, value):
        self.data[i][j] = value

    def add(self, other):
        result = Matrix(self.rows, self.cols)

        for i in range(self.rows):
            for j in range(self.cols):
                result.data[i][j] = self.data[i][j] + other.data[i][j]

        return result

    def multiply_number(self, number):
        result = Matrix(self.rows, self.cols)

        for i in range(self.rows):
            for j in range(self.cols):
                result.data[i][j] = self.data[i][j] * number

        return result

    def multiply(self, other):
        result = Matrix(self.rows, other.cols)

        for i in range(self.rows):
            for j in range(other.cols):
                for k in range(self.cols):
                    result.data[i][j] += self.data[i][k] * other.data[k][j]

        return result

    def determinant(self):
        if self.rows == 1:
            return self.data[0][0]

        elif self.rows == 2:
            return (self.data[0][0] * self.data[1][1]
                    - self.data[0][1] * self.data[1][0])

        else:
            det = 0
            for j in range(self.cols):
                minor = []

                for i in range(1, self.rows):
                    row = self.data[i].copy()
                    row.pop(j)
                    minor.append(row)

                M = Matrix(minor)

                det += (-1)**j * self.data[0][j] * M.determinant()

            return det


A = Matrix([[1, 2], [3, 4]])
B = Matrix([[5, 6], [7, 8]])
C = Matrix(2, 3)

print("Матрица A:")
A.show()

print("Матрица B:")
B.show()

print("Нулевая матрица:")
C.show()

print("Доступ к элементу:")
print(A.get(0, 1))

print("Сложение:")
A.add(B).show()

print("Умножение на число:")
A.multiply_number(3).show()

print("Умножение матриц:")
A.multiply(B).show()

print("Определитель A:")
print(A.determinant())



