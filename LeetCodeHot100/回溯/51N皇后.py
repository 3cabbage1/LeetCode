class Solution:
    def __init__(self):
        self.result = []
        self.records = []

    def isValid(self, index_i, index_j):
        for item in self.records:
            if item[1] == index_j:
                return False
            if abs(item[0] - index_i) == abs(item[1] - index_j):
                return False
        return True

    def chessFormat(self, n):
        tem_result = []
        for item in self.records:
            str = "{a}Q{b}".format(a='.' * item[1], b='.' * (n - item[1] - 1))
            tem_result.append(str)
        return tem_result

    def backtracking(self, index_i, n):
        if index_i == n:
            self.result.append(self.chessFormat(n))
            return
        for j in range(n):
            tem_item = [index_i, j]
            if not self.isValid(tem_item[0], tem_item[1]):
                continue
            self.records.append(tem_item)
            self.backtracking(index_i + 1, n)
            self.records.pop()

    def solveNQueens(self, n: int) -> list[list[str]]:
        self.backtracking(0, n)
        return self.result


if __name__ == '__main__':
    s = Solution()
    print(s.solveNQueens(4))
