class Solution:
    def minOperations(self, logs: List[str]) -> int:
        res = []
        for op in logs:
            if res and op == "../":
                res.pop()
            elif not res and op == "../":
                continue
            elif op == "./":
                continue
            else:
                res.append("x")
        return len(res)