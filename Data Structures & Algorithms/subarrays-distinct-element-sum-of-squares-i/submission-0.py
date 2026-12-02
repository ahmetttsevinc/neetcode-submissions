class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        n = len(nums)

        def subarrays(arr):

            result = []
            for i in range(n):
                for j in range(i+1,n+1):
                    result.append(arr[i:j])


            return result

        res = 0
        for array in subarrays(nums):
            res += len(set(array))**2


        return res


