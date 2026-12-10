class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:

        g.sort()
        s.sort()
        
        i = 0 # g[i]
        j = 0 # s[j]

        counter = 0

        while i < len(g) and j < len(s):
            if g[i] <= s[j]:
                counter += 1
                i += 1
            j += 1

        return counter