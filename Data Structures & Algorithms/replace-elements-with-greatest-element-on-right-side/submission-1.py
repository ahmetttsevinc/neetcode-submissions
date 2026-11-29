class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:


        right_max = -1
        temp = 0

        for i in range(len(arr) -1,-1,-1):
            temp = right_max
            
            if arr[i] > right_max:
                right_max = arr[i]
            arr[i] = temp


        return arr