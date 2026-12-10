# 代码随想录
# coin可重复取，遍历类似完全背包j++正向遍历
# dp[j]: 能凑出j价值的最少硬币数（so凑不出的初始化取的float("inf")正无穷）
# dp[j]=min(dp[j],dp[j-coins[i]+1) （不选这个coins[i]，选这个coins[i]）
## （凑足总额为j - coins[i]的最少个数为dp[j - coins[i]]，那么只需要加上一个钱币coins[i]即dp[j - coins[i]] + 1就是dp[j]（考虑coins[i]））
# 初始化: dp[0]:0 dp[j>0]:float("inf")
# 遍历: i++ j++（类似完全背包，j++正向遍历保证能重复取物）

class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        if amount == 0:
            return 0
        ### !!!注意除dp[0]外其他值初始化为无穷大float("inf")
        ### 才能在后续选较小值时区分开只初始化的
        dp=[float("inf")]*(amount+1)
        dp[0]=0
        for i in range(len(coins)):
            for j in range(coins[i],amount+1): # 完全背包j++正序遍历（保证能重复取物） # 区别：01背包j--倒序遍历（保证每个物件只被取一次）
                    dp[j]=min(dp[j],dp[j-coins[i]]+1)

        if dp[amount]==float("inf"):
            return -1
        return dp[amount]

if __name__ == '__main__':
    s = Solution()
    print(s.coinChange([2], 3))