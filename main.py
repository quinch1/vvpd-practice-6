from input_utils import read_choice, read_positive_int
from matrix_io import create_manual, create_random, show_matrix
from tasks import task14, task16, task30, task31, task32


def functions_menu(matrix):
    while True:
        print('\nФункции варианта 11')
        print('1. Функция 14 — деление на наибольший по модулю элемент')
        print('2. Функция 16 — строки с числом 10')
        print('3. Функция 30 — отражение матрицы')
        print('4. Функция 31 — сумма положительных элементов')
        print('5. Функция 32 — удаление строки и столбца')
        print('0. Назад')

        choice = read_choice('Выберите пункт: ', {'0', '1', '2', '3', '4', '5'})

        if choice == '0':
            return matrix

        if matrix is None or not matrix or not matrix[0]:
            print('Сначала создайте массив.')
            continue

        try:
            if choice == '1':
                show_matrix(task14(matrix))

            elif choice == '2':
                rows = task16(matrix)
                print('Номера строк:', rows)

            elif choice == '3':
                matrix = task30(matrix)
                show_matrix(matrix)

            elif choice == '4':
                print('Сумма:', task31(matrix))

            elif choice == '5':
                row, col, matrix = task32(matrix)
                print('Удалены строка', row, 'и столбец', col)
                show_matrix(matrix)

        except ValueError as error:
            print(error)


def main():
    height = 0
    width = 0
    matrix = None

    while True:
        print('\nГлавное меню')
        print('1. Ввод размера массива')
        print('2. Создание массива')
        print('3. Просмотр созданного массива')
        print('4. Выполнение функций')
        print('5. Выход')

        choice = read_choice('Выберите пункт: ', {'1', '2', '3', '4', '5'})

        if choice == '1':
            height = read_positive_int('Высота: ')
            width = read_positive_int('Ширина: ')
            matrix = None
            print('Размер:', height, 'x', width)

        elif choice == '2':
            if height == 0:
                print('Сначала введите размер массива.')
                continue

            print('1. Вручную')
            print('2. Автоматически')
            print('0. Назад')
            method = read_choice('Выберите пункт: ', {'0', '1', '2'})

            if method == '1':
                matrix = create_manual(height, width)
                print('Массив создан.')
            elif method == '2':
                matrix = create_random(height, width)
                print('Массив создан.')

        elif choice == '3':
            if matrix is None:
                print('Сначала создайте массив.')
            else:
                show_matrix(matrix)

        elif choice == '4':
            matrix = functions_menu(matrix)

        elif choice == '5':
            print('Программа завершена.')
            break


if __name__ == '__main__':
    main()
