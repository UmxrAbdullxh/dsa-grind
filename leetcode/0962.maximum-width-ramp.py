class Solution:
    def maxWidthRamp(self, nums: list[int]) -> int:
        stack = []
        width = 0
        for i in range(len(nums)):
            if not stack or nums[i] <= nums[stack[-1]]:
                stack.append(i)
        for j in range(len(nums)-1,-1,-1):
            start = len(stack)-1
            while start >= 0 and nums[j] >= nums[stack[start]]:
                idx = stack.pop()
                width = max(width, j-idx)
                start -= 1
        return width
