class Solution:
    def reverseWords(self, s: str) -> str:
        res = []
        word = []
        for c in s:
            if c != " ":
                word.append(c)
            else:
                res.append("".join(reversed(word)))
                word = []
        res.append("".join(reversed(word)))

        return " ".join(res)