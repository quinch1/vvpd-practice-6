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