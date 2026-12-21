class Solution:
    def validWordSquare(self, words: List[str]) -> bool:
        for i in range(len(words)):

            word = []
            for j in range(len(words)):
                if i < len(words[j]):
                    word.append(words[j][i])
            if words[i] == "".join(word):
                continue
            else: return False

        return True