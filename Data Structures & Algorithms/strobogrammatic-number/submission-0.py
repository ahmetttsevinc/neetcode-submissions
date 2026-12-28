class Solution:
    def isStrobogrammatic(self, num: str) -> bool:
        dict = {
            '8' : '8',
            '6' : '9',
            '9' : '6',
            '0' : '0',
            '1' : '1'
            }
        left , right = 0, len(num)-1
        while left <= right:
            if dict.get(num[left]) != num[right]:
                return False
            left += 1
            right -= 1
        return True