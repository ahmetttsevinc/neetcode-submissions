class Solution:
    def isDecomposable(self, s: str) -> bool:
        pair_count=0
        i = 0
        while i < len(s):
            group_lenght = 0
            j = i
            while j < len(s) and s[i]==s[j]:
                group_lenght += 1
                j += 1
            if group_lenght%3==1:
                return False
            elif group_lenght%3==2:
                pair_count += 1
                i = j
            i = j
        return pair_count == 1
