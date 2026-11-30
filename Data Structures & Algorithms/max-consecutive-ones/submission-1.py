class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        maksimum= 0
        counter=0
        for i in nums:
            if i == 1:
                counter +=1
            else:
                maksimum = max(maksimum, counter)
                counter = 0
        maksimum = max(maksimum, counter)
        return maksimum