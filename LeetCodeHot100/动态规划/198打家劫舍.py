class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        dp = [0] * len(nums)
        dp[0] = nums[0]
        dp[1] = max(nums[0], nums[1])
        for j in range(2, len(nums)):
            dp[j] = max(dp[j - 1], dp[j - 2] + nums[j])
        return dp[-1]


if __name__ == '__main__':
    s = Solution()
    print(s.rob([1, 2, 3, 1]))
