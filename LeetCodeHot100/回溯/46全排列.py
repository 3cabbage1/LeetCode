class Solution:
    def __init__(self):
        self.result = []
        self.arr = []

    def backtracking(self, nums):
        if not nums:
            self.result.append(self.arr.copy())
            return
        for num in nums:
            self.arr.append(num)
            next_nums = nums.copy()
            next_nums.remove(num)  # 用一布尔值数组标记当前已使用情况时间复杂度会更省
            self.backtracking(next_nums)
            self.arr.pop()

    def permute(self, nums: list[int]) -> list[list[int]]:
        self.backtracking(nums)
        return self.result


if __name__ == '__main__':
    s = Solution()
    print(s.permute([1, 2, 3]))
