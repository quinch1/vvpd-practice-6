import random

from input_utils import read_number


def create_manual(height, width):
    matrix = []

    for row_index in range(height):
        row = []
        for col_index in range(width):
            value = read_number(f'Элемент [{row_index}][{col_index}]: ')
            row.append(value)
        matrix.append(row)

    return matrix


def create_random(height, width):
    matrix = []

    for row_index in range(height):
        row = []
        for col_index in range(width):
            row.append(random.randint(0, 100))
        matrix.append(row)

    return matrix


def show_matrix(matrix):
    if not matrix or not matrix[0]:
        print('Массив пуст.')
        return

    for row in matrix:
        for value in row:
            print(f'{value:g}', end=' ')
        print()