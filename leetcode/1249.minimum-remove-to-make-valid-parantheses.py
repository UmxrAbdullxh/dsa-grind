class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        open_stack = []
        close_stack = []
        for i, n in enumerate(s):
            if n == '(':
                open_stack.append(i)
            elif n == ')':
                if open_stack:
                    open_stack.pop()
                else:
                    close_stack.append(i)
        comb = open_stack + close_stack
        rem = {n:1 for n in comb}
        return "".join(n for i,n in enumerate(s) if i not in rem) 
        