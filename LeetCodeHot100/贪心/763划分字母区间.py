# 代码随想录，先统计各字母出现的最远位置，再找分割点(当前下标i==当前出现的字母中的最远出现位置cur_max_index)即可
# 两次遍历,2n->时间复杂度O(n)
class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        dic = {}
        result = []
        cur_max_index = 0
        count = 0
        for i in range(len(s)):
            dic[s[i]] = i
        for i in range(len(s)):
            count += 1
            if dic[s[i]] > cur_max_index:
                cur_max_index = dic[s[i]]
            if i == cur_max_index:
                result.append(count)
                count = 0
        return result


if __name__ == '__main__':
    s = Solution()
    print(s.partitionLabels("ababcbacadefegdehijhklij"))

# 我的：麻烦，时间复杂度太高，不断回头处理：
# class Solution:
#     def partitionLabels(self, s: str) -> list[int]:
#         dic={}
#         result = []
#         for i in range(0, 26):
#             dic[chr(ord('a') + i)] = -1
#         for char in s:
#             if dic[char] == -1:
#                 dic[char] = len(result)
#                 result.append(1)
#             else:
#                 index = dic[char]
#                 for i in range(0, 26):
#                     if dic[chr(ord('a') + i)] == -1:
#                         continue
#                     if dic[chr(ord('a') + i)] > index:
#                         dic[chr(ord('a') + i)] = index
#                 sum = 1
#                 for i in range(index, len(result)):
#                     sum += result[i]
#                 result = result[:index]
#                 result.append(sum)
#         return result
