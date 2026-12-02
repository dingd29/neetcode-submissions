class Solution:
    def isValid(self, s: str) -> bool:
        if (len(s) % 2 ==1):
            return False
        stack = []
        d = {'(': ')', '{': '}', '[': ']'}
        for i in range(len(s)):
            if (s[i] in d):
                stack.append(s[i])
            else:
                if (not stack or s[i] != d[stack.pop()]):
                    return False
        if (stack):
            return False
        return True