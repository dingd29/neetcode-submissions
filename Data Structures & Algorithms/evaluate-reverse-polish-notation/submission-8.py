class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        ops = {
        '+': lambda a, b: a + b,
        '-': lambda a, b: a - b,
        '*': lambda a, b: a * b,
        '/': lambda a, b: int(a / b)
        }
        for s in tokens:
            if s not in ops:
                stack.append(int(s))
            else:
                op = ops[s]
                b = stack.pop()
                a=stack.pop()
                stack.append(op(a,b))
        return stack[0]