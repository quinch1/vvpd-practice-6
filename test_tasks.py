"""Проверки пяти функций варианта 11."""

import unittest

from tasks import task14, task16, task30, task31, task32


class MatrixTests(unittest.TestCase):
    def setUp(self):
        self.matrix = [[2, 10, -4], [0, 5, 6], [7, 8, 9]]

    def test_divide_by_signed_maximum(self):
        self.assertEqual(task14([[-4, 2]]), [[1, -0.5]])

    def test_zero_matrix(self):
        with self.assertRaises(ValueError):
            task14([[0, 0]])

    def test_rows_with_ten(self):
        self.assertEqual(task16(self.matrix), [1])
        self.assertEqual(task16([[10, 10], [1, 0], [0, 10]]), [1, 3])
        self.assertEqual(task16([[1]]), [])

    def test_reflection(self):
        expected = [[9, 6, -4], [8, 5, 10], [7, 0, 2]]
        self.assertEqual(task30(self.matrix), expected)
        self.assertEqual(task30(expected), self.matrix)

    def test_rectangle(self):
        with self.assertRaises(ValueError):
            task30([[1, 2, 3], [4, 5, 6]])

    def test_positive_sum(self):
        self.assertEqual(task31(self.matrix), 36)
        self.assertEqual(task31(task30(self.matrix)), 38)
        self.assertEqual(task31([[0, 7], [-1, -2]]), 0)

    def test_remove_row_and_column(self):
        self.assertEqual(task32(self.matrix), (1, 3, [[0, 5], [7, 8]]))
        self.assertEqual(task32([[3, -1], [-1, 2]]), (1, 2, [[-1]]))

    def test_single_element(self):
        self.assertEqual(task32([[5]]), (1, 1, []))


if __name__ == "__main__":
    unittest.main()
