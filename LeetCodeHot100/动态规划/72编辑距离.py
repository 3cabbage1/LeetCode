class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        dp = []
        if len(word1) == 0 or len(word2) == 0:
            return max(len(word1), len(word2))
        for i in range(len(word1)):
            dp.append([])
            for j in range(len(word2)):
                if i == 0 and j == 0:
                    if word1[i] == word2[j]:
                        dp[i].append(0)
                    else:
                        dp[i].append(1)
                    continue
                dp[i].append(max(i, j) + 1)

        for i in range(0, len(word1)):
            for j in range(0, len(word2)):
                if i == 0 and j == 0:
                    continue

                if word1[i] == word2[j]:
                    if i == 0:
                        dp[i][j] = j
                        continue
                    if j == 0:
                        dp[i][j] = i
                        continue
                    dp[i][j] = dp[i - 1][j - 1]
                else:
                    if i == 0:
                        dp[i][j] = dp[i][j - 1] + 1
                        continue
                    if j == 0:
                        dp[i][j] = dp[i - 1][j] + 1
                        continue
                    dp[i][j] = min(dp[i - 1][j - 1], dp[i - 1][j], dp[i][j - 1]) + 1

        return dp[-1][-1]


if __name__ == '__main__':
    s = Solution()
    print(s.minDistance("sea", "eat"))
