class Solution:
    def minimizedMaximum(self, n: int, quantities: list[int]) -> int:
        """
        Search space can be from 0 to max(quantities)?
        For feasibility, how do i distribute?
        q // x + q % x?
        """
        def feasible(x):
            total_quanitity = 0
            for q in quantities:
                total_quanitity += math.ceil(q / x)
            if total_quanitity <= n:
                return True
            else:
                return False

        
        lo, hi = 1, max(quantities)
        while lo < hi:
            mid = (lo + hi) // 2
            if feasible(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
        