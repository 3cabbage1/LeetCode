# 代码随想录：
# dp[i]:[0,i]必须 以nums[i]结尾 的最长严格递增子序列长度
# dp[i]= if nums[i]<nums[j]（j属于[0,i-1]）-> dp[i]=max(dp[i],dp[j]+1)（找出[0,i]以nums[i]结尾的最长严格递增子序列长度）
# 初始化：dp[]=1
# !最终返回的是dp中的max而非dp[-1]

class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        dp = [1] * len(nums)
        result = 1
        for i in range(1, len(nums)):
            for j in range(i):
                if nums[i] > nums[j]:
                    dp[i] = max(dp[i], dp[j] + 1)
            if dp[i] > result:
                result = dp[i]
        return result


if __name__ == '__main__':
    s = Solution()
    print(s.lengthOfLIS([10, 9, 2, 5, 3, 7, 101, 18]))
