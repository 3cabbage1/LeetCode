class Solution:
    def getMaxNextStep(self, nums, max_right, i):
        max_next_step = nums[i] + i
        while i <= max_right:
            next_step = nums[i] + i
            if next_step > max_next_step:
                max_next_step = next_step
            i += 1
        return max_next_step

    def jump(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return 0
        max_next_step = nums[0]
        count = 1
        i = 0
        while max_next_step < len(nums) - 1:
            cur_max_step = max_next_step
            max_next_step = self.getMaxNextStep(nums, max_next_step, i)
            i = cur_max_step + 1
            count += 1
        return count


if __name__ == '__main__':
    s = Solution()
    print(s.jump([7, 0, 9, 6, 9, 6, 1, 7, 9, 0, 1, 2, 9, 0, 3]))  # out:2
