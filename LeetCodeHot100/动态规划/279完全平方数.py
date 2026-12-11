class Solution:
    def numSquares(self, n: int) -> int:
        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        i = 1
        while i ** 2 <= n:  # 也可以用 for i in range(1, int(n ** 0.5) + 1): ## python 开根直接n**0.5即可
            for j in range(i ** 2, n + 1):
                dp[j] = min(dp[j], dp[j - i ** 2] + 1)
                # print(f"i:{i},j:{j},dp:{dp}")
            i += 1
        return int(dp[n])


if __name__ == '__main__':
    s = Solution()
    print(s.numSquares(12))
