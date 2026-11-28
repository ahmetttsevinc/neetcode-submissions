class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        j = 0
        for val in t:
            if j < len(s) and val == s[j]:
                j += 1
            if j == len(s): return True
        return False