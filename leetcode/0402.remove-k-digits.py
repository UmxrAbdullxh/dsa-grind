class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        stack = [] # monotonically decreasing?, should hold k digits
        N = len(num)
        res_len = N - k
        for i, n in enumerate(num):
            while(stack and int(stack[-1]) > int(n) and len(stack)-1 + N-i >= res_len):
                stack.pop()
            if len(stack) < res_len:
                stack.append(n)
        return "".join(stack).lstrip('0') or "0"
