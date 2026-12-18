# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        """
        Search space is within 1, n.
        If isBadVersion(n) gives false, then every version till n is false, so we need to search ahead
        Else seach backward
        """
        l, r = 1, n
        res = float("inf")
        while l <= r:
            mid = (l+r) // 2
            if isBadVersion(mid):
                res = min(res, mid)
                r = mid-1
            else:
                l = mid+1
        return res
        