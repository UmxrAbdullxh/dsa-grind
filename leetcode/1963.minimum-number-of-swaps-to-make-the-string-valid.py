class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        stack = []
        add = 0
        for i in s:
            if i == '(':
                stack.append(i)
            else:
                if stack:
                    stack.pop()
                else:
                    add += 1
        return add + len(stack)
        