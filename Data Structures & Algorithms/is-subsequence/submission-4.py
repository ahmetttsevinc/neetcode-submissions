class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        j = 0
        for val in t:
            if s and j < len(s) and val == s[j]:
                j+=1
        
        return j == len(s)