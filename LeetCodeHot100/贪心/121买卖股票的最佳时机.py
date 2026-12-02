class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        result = 0
        if len(prices) == 1:
            return 0
        l, r = 0, 1
        while r < len(prices):
            gap = prices[r] - prices[l]
            if gap < 0:  # 当前右指针的比之前起点左指针的还小
                # 所以更新左指针为当前右指针，这样再往后滑同样终点但起点更小
                l = r
                # 保证r>l
                r += 1
            else:
                r += 1
            if gap > result:
                result = gap
        return result


if __name__ == '__main__':
    s = Solution()
    print(s.maxProfit([2, 1, 2, 1, 0, 1, 2]))
