class Solution:
    def generate(self, numRows: int) -> List[List[int]]:

        res = [[1]]

        temp = []
        for _ in range(numRows-1):
            temp.append(1)
            for i in range(len(res[-1])-1):
                temp.append(res[-1][i]+res[-1][i+1])
            temp.append(1)
            res.append(temp)
            temp = []

        return res
