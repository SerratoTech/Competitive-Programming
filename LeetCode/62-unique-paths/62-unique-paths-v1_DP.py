class Solution:
    MOD = 2 * 10 ** 9

    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[1 if i == 0 or j == 0 else 0 for j in range(n)] for i in range(m)]
        dp[0][0] = 1

        mod = lambda x: x % self.MOD

        for i in range(1, m):
            for j in range(1, n):
                dp[i][j] = mod(dp[i][j - 1] + dp[i - 1][j])

        return dp[m - 1][n - 1]