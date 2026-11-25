from typing import List

class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        answer = []
        chessboard = [["."] * n for _ in range(n)]

        column = set()
        negativeDiag = set()
        positiveDiag = set()

        def backtracking(i):
            if i == n:
                answer.append(["".join(row) for row in chessboard])
                return

            for j in range(n):
                if j in column or (i - j) in negativeDiag or (i + j) in positiveDiag:
                    continue

                column.add(j)
                # Tutaj dzieje się cała magia optymalizująca
                # przekątna \	    i - j	(0, 1) i (1, 2) dają -1
                # przekątna /	    i + j	(0, 2) i (1, 1) dają 2
                negativeDiag.add(i - j)
                positiveDiag.add(i + j)

                chessboard[i][j] = "Q"
                backtracking(i + 1)
                chessboard[i][j] = "."

                column.remove(j)
                negativeDiag.remove(i - j)
                positiveDiag.remove(i + j)

        backtracking(0)
        return answer

