class Solution:
    def generate(self, numRows: int) -> List[List[int]]:


        if numRows == 1:
            return [[1]]
        
        if numRows == 2:
            return [[1],[1,1]]

        res = [[1],[1,1]]

        temp = []

        for _ in range(numRows-2):
            temp.append(1)
            
            for i in range(len(res[-1])-1):
                temp.append(res[-1][i]+res[-1][i+1])


            temp.append(1)


            res.append(temp)
            temp = []

        return res
