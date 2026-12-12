class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        dp = [False] * (len(s) + 1)
        dp[0] = True
        for j in range(len(s) + 1):
            for w in wordDict:
                if j >= len(w):
                    dp[j] = dp[j] or (dp[j - len(w)] and w == s[j - len(w):j])
                    # print(f"j:{j},w:{w},dp:{dp}")
        return dp[-1]


if __name__ == '__main__':
    s = Solution()
    print(s.wordBreak("applepenapple", ["apple", "pen"]))
