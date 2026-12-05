class Solution:
    def mostCompetitive(self, nums: list[int], k: int) -> list[int]:
        stack = [] # should be of length k
        for i, n in enumerate(nums):
            while (stack and n < stack[-1] and (len(stack)-1 + len(nums)-i) >=k):
                stack.pop() 
            if len(stack) < k:
                stack.append(n)
        return stack
        