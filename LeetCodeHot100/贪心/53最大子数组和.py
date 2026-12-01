class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        right = 1
        max = nums[0]
        sum = nums[0]
        while right < len(nums):
            tem_sum = nums[right]
            if sum > 0:  # 前面的子数组和为正加上才有用，能变大
                tem_sum += sum
            sum = tem_sum  # 否则不加上前缀
            if sum > max:
                max = sum
            right += 1

        return max


if __name__ == '__main__':
    s = Solution()
    print(s.maxSubArray([5, 4, -1, 7, 8]))
