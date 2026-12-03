class Solution:
    def canJump(self, nums: list[int]) -> bool:
        i, _max = 0, 0
        while i <= _max and i < len(nums) - 1:
            cur_max_index = i + nums[i]
            if cur_max_index > _max:
                _max = cur_max_index
            i += 1
        if _max < len(nums) - 1:
            return False
        return True


if __name__ == '__main__':
    s = Solution()
    print(s.canJump([2, 3, 1, 1, 4]))
