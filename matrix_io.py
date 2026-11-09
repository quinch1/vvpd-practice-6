import random

from input_utils import read_number


def create_manual(height, width):
    return [[read_number(f'Элемент [{row}][{col}]: ')
             for col in range(width)] for row in range(height)]