class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = []
        for i in range(m + 1):
            dp.append([])
            for j in range(n + 1):
                if i == 1 or j == 1:
                    dp[i].append(1)
                else:
                    dp[i].append(0)
        for i in range(2, m + 1):
            for j in range(2, n + 1):
                dp[i][j] = dp[i][j - 1] + dp[i - 1][j]
        return dp[m][n]


if __name__ == '__main__':
    s = Solution()
    print(s.uniquePaths(3, 3))
