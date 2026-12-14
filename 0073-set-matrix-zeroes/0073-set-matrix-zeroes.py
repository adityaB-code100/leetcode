
class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        m = len(matrix)
        n = len(matrix[0])

        iset = set()
        jset = set()

        for i in range(m):
            for j in range(n):
                if matrix[i][j] == 0:
                    iset.add(i)
                    jset.add(j)

        # Make rows zero
        for i in iset:
            for j in range(n):
                matrix[i][j] = 0

        # Make columns zero
        for i in jset:
            for j in range(m):
                matrix[j][i] = 0
