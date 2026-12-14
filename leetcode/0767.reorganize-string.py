class Solution:
    def reorganizeString(self, s: str) -> str:
        N = len(s)
        hq = []
        freq = {}
        res = []
        for i in s:
            freq[i] = freq.get(i, 0) + 1
        for key, val in freq.items():
            hq.append((-val, key))
        heapq.heapify(hq)
        while len(hq) >= 2:
            f1, c1 = heapq.heappop(hq)
            f2, c2 = heapq.heappop(hq)
            res += [c1, c2]
            if f1+1:
                heapq.heappush(hq, (f1+1, c1))
            if f2+1:
                heapq.heappush(hq, (f2+1, c2))
        if hq:
            f, c = hq[0]
            if f < -1:
                return ""
            res.append(c)
        return "".join(res) 
        