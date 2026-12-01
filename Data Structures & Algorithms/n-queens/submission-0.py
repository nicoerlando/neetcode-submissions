class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:

        colSet = set()
        pDiagSet = set()
        nDiagSet = set()

        res = []
        board = [["."] * n for i in range(n)]

        def backtrack(r):
            if r == n:
                resCopy = ["".join(row) for row in board]
                res.append(resCopy)

            for c in range(n):
                if c in colSet or (r + c) in pDiagSet or (r - c) in nDiagSet:
                    continue

                colSet.add(c)
                pDiagSet.add(r + c)
                nDiagSet.add(r - c)
                board[r][c] = "Q"

                backtrack(r + 1)

                colSet.remove(c)
                pDiagSet.remove(r + c)
                nDiagSet.remove(r - c)
                board[r][c] = "."


        backtrack(0)
        return res





        