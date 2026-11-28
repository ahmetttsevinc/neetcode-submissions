class Solution:
    def removeVowels(self, s: str) -> str:

        vowels = "aeiou"

        return "".join(c for c in s if c not in vowels)
