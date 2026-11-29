class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:


        i = 0
        while i < len(arr)-1:
            maximum = 0
            j = i + 1
            while j < len(arr):
                if arr[j] > maximum:
                    maximum = arr[j]
                j += 1
            arr[i] = maximum
            i += 1
        arr[-1] = -1
        return arr
