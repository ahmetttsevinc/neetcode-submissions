class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        temp = ""

        for token in tokens:
            if len(stack) > 1 and token == "+":
                temp = int(stack.pop())
                stack.append(int(stack.pop()) + temp)
            elif len(stack) > 1 and token == "-":
                temp = int(stack.pop())
                stack.append(int(stack.pop()) - temp)
            elif len(stack) > 1 and token == "*":
                temp = int(stack.pop())
                stack.append(int(stack.pop()) * temp)
            elif len(stack) > 1 and token == "/":
                temp = int(stack.pop())
                stack.append(int(int(stack.pop()) / temp))
            else:
                stack.append(int(token))

        
        return stack[0]
