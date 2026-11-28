class Solution:
    def sumOfDigits(self, nums: List[int]) -> int:
        

        if sum(int(i) for i in str(min(nums))) % 2 == 0:
            return 1

        return 0