class Solution:
    def removeVowels(self, s: str) -> str:

        array = []
        for c in s:
            if c == "a" or c == "e" or c == "i" or c == "o" or c == "u":
                continue
            array.append(c)
        

        return "".join(array)
