class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        n = len(grid)
        m = len(grid[0])
        f = [[1] * m for r in range(n)]
        ans = 0

        for i in range(n - 1, -1, -1):
            for j in range(m):
                if grid[i][j] == 0:
                    f[i][j] = -1
                elif i == n - 1 or j == 0 or j == m - 1:
                    f[i][j] = 0
                else :
                    f[i][j] = min(f[i + 1][j - 1], f[i + 1][j], f[i + 1][j + 1]) + 1
                    ans += f[i][j]

        for i in range(n):
            for j in range(m):
                if grid[i][j] == 0:
                    f[i][j] = -1
                elif i == 0 or j == 0 or j == m - 1:
                    f[i][j] = 0
                else :
                    f[i][j] = min(f[i - 1][j - 1], f[i - 1][j], f[i - 1][j + 1]) + 1
                    ans  += f[i][j]
        
        return ans