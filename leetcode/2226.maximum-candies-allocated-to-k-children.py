class Solution:
    def maximumCandies(self, candies: list[int], k: int) -> int:
        """
        Search range should be 1 to max(candies)?
        if k > sum(candies), then answer should be 0.
        """
        def feasible(x):
            return sum((c // x for c in candies)) >= k

        lo, hi = 0, max(candies)
        
        while lo < hi:
            mid = (lo + hi + 1) // 2  # round UP to avoid infinite loop
            if feasible(mid):
                lo = mid              # mid works, try bigger
            else:
                hi = mid - 1
        return lo
        