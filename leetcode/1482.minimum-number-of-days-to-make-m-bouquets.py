class Solution:
    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
        """
        Search space should be min(bloomDay) to max(bloomDay)
        return early if m * k > len(bloomDay)
        On a given x, we need to check if we can make m bouquets?
        If yes, then reduce the search space. If no, increase the search space.
        How to check if we can make m bouquets given x? x >= b
        """
        if m * k > len(bloomDay):
            return -1 
        
        def feasible(x):
            run = bouquets = 0
            for d in bloomDay:
                if d <= x:
                    run += 1
                    if run == k:
                        bouquets += 1
                        run = 0
                else:
                    run = 0
            return bouquets >= m

        
        lo, hi = min(bloomDay), max(bloomDay)
        while lo < hi:
            mid = (lo + hi) // 2
            if feasible(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
        