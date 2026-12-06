class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()
        result = []  # intervals.sort(key=lambda x: x[0])  # 按照区间的左边界进行排序
        result.append(intervals[0])
        for i in range(1, len(intervals)):
            if intervals[i][0] > result[-1][1]:
                result.append(intervals[i])
            else:
                new_end = max(result[-1][1], intervals[i][1])
                result[-1][1] = new_end
        return result


if __name__ == '__main__':
    solution = Solution()
    print(solution.merge([[2, 3], [4, 5], [6, 7], [8, 9], [1, 10]]))
