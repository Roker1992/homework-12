# Задание №1
import random

def generate_matrix(rows, cols, min_val=-100, max_val=100):

    matrix = []
    for i in range(rows):
        row = []
        for i in range(cols):
            row.append(random.randint(min_val, max_val))
        matrix.append(row)
    return matrix

def add_matrices(matrix_1, matrix_2):

    if len(matrix_1) != len(matrix_2):
        return None
    
    for i in range(len(matrix_1)):
        if len(matrix_1[i]) != len(matrix_2[i]):
            return None

    result = []
    for i in range(len(matrix_1)):
        row = []
        for j in range(len(matrix_1[i])):
            row.append(matrix_1[i][j] + matrix_2[i][j])
        result.append(row)
    
    return result

def print_matrix(matrix, name="Матрица"):

    print(f"{name}:")
    for row in matrix:
        print(row)
    print()

ROWS = 10
COLUMNS = 10

matrix_1 = generate_matrix(ROWS, COLUMNS)
matrix_2 = generate_matrix(ROWS, COLUMNS)

print_matrix(matrix_1, "Матрица 1 (случайная)")
print_matrix(matrix_2, "Матрица 2 (случайная)")

matrix_3 = add_matrices(matrix_1, matrix_2)

if matrix_3 is None:
    print("Ошибка: матрицы имеют разную размерность, сложение невозможно.")
else:
    print_matrix(matrix_3, "Матрица 3 (сумма)")