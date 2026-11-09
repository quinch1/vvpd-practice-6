def task14(matrix):
    divisor = matrix[0][0]

    for row in matrix:
        for value in row:
            if abs(value) > abs(divisor):
                divisor = value

    if divisor == 0:
        raise ValueError('Все элементы равны нулю, делить нельзя.')

    result = []
    for row in matrix:
        new_row = []
        for value in row:
            new_row.append(value / divisor)
        result.append(new_row)

    return result


def task16(matrix):
    row_numbers = []

    for index in range(len(matrix)):
        if 10 in matrix[index]:
            row_numbers.append(index + 1)

    return row_numbers


def task30(matrix):
    size = len(matrix)

    if len(matrix[0]) != size:
        raise ValueError('Для этой функции нужен квадратный массив.')

    result = []

    for row_index in range(size):
        new_row = []

        for col_index in range(size):
            old_row = size - 1 - col_index
            old_col = size - 1 - row_index
            new_row.append(matrix[old_row][old_col])

        result.append(new_row)

    return result


def task31(matrix):
    total = 0

    for row in matrix:
        if 0 in row:
            continue

        for value in row:
            if value > 0:
                total += value

    return total


def task32(matrix):
    min_value = matrix[0][0]
    min_row = 0
    min_col = 0

    for row_index in range(len(matrix)):
        for col_index in range(len(matrix[row_index])):
            if matrix[row_index][col_index] < min_value:
                min_value = matrix[row_index][col_index]
                min_row = row_index
                min_col = col_index

    result = []

    for row_index in range(len(matrix)):
        if row_index == min_row:
            continue

        new_row = []
        for col_index in range(len(matrix[row_index])):
            if col_index != min_col:
                new_row.append(matrix[row_index][col_index])

        result.append(new_row)

    return min_row + 1, min_col + 1, result
