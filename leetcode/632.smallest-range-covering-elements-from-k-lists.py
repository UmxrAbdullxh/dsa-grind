class Solution:
    def smallestRange(self, nums: list[list[int]]) -> list[int]:
        k = len(nums)
        left = right = nums[0][0]
        hq = []
        for i in range(k):
            l = nums[i]
            left = min(left, l[0])
            right = max(right, l[0])
            heapq.heappush(hq, (l[0], i, 0))
        res = [left, right]
        while True:
            val, lst, idx = heapq.heappop(hq)
            if idx >= len(nums[lst])-1:
                break
            next_val = nums[lst][idx+1]
            heapq.heappush(hq, (next_val, lst, idx+1))
            right = max(right, next_val)
            left = hq[0][0]
            if right - left < res[1] - res[0]:
                res = [left, right]
        return res
        