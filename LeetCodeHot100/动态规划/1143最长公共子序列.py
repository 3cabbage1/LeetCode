class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        dp=[]
        i_first=float('inf')
        j_first=float('inf')
        for i in range(len(text1)):
            dp.append([])
            for j in range(len(text2)):
                if (i==0 or j==0) and text1[i]==text2[j]:
                    if i==0:
                        j_first=j
                    if j==0:
                        i_first=i
                    dp[i].append(1)
                elif i>=i_first or j>=j_first:
                    dp[i].append(1)
                else:
                    dp[i].append(0)
        for i in range(1,len(text1)):
            for j in range(1,len(text2)):
                if text1[i]==text2[j]:
                    dp[i][j]=dp[i-1][j-1]+1
                else:
                    dp[i][j]=max(dp[i-1][j],dp[i][j-1])
                # print(f"i{i},j:{j},dp:{dp}")

        return dp[-1][-1]



if __name__ == '__main__':
    s = Solution()
    print(s.longestCommonSubsequence("bsbininm", "jmjkbkjkv"))