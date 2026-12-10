class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        sum = 0
        for num in nums:
            sum += num
        if sum % 2 != 0:
            return False
        target = sum // 2
        dp = [0] * (target + 1)
        for i in range(len(nums)):
            for j in range(target, nums[i] - 1, -1):  # range的左闭右开[start,end)的右开是指下一步是end时停止
            # 比如这里：end==nums[i]-1，当j==nums[i]，下一步即将继续-1为nums[i]-1时判断停止
                # print(f"j:{j}, num:{nums[i]}")
                dp[j] = max(dp[j], dp[j - nums[i]] + nums[i])
                # print(f"dp:{dp}")
        if dp[-1] == target:
            return True
        return False


if __name__ == '__main__':
    s = Solution()
    print(s.canPartition([6, 2, 2]))
