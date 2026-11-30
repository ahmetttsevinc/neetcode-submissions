class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        maksimum= 0
        counter=0
        for i in nums:
            if i == 1:
                counter +=1
            else:
                if counter > maksimum:
                    maksimum = counter
                counter = 0
        if counter > maksimum:
            maksimum = counter
        return maksimum