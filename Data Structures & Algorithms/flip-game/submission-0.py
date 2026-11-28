class Solution:
    def generatePossibleNextMoves(self, currentState: str) -> List[str]:

        res = []

        for i in range(len(currentState)):
            if currentState[i] == "-": continue

            if len(currentState)-1 > i and currentState[i] == "+" and currentState[i+1] == "+":
                res.append(currentState[:i] + "--" + currentState[i+2:])






        return res
