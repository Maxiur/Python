import unittest

from Queens import Solution


class NQueensTests(unittest.TestCase):
    def test_four_queens_has_two_solutions(self):
        expected = [
            [".Q..", "...Q", "Q...", "..Q."],
            ["..Q.", "Q...", "...Q", ".Q.."],
        ]

        self.assertCountEqual(Solution().solveNQueens(4), expected)

    def test_one_queen_has_one_solution(self):
        self.assertEqual(Solution().solveNQueens(1), [["Q"]])


if __name__ == "__main__":
    unittest.main()
