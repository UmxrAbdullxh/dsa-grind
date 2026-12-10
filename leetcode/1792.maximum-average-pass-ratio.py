class Solution:
    def maxAverageRatio(self, classes: list[list[int]], extraStudents: int) -> float:
        hq = []
        for c in classes:
            old = c[0]/c[1]
            new = (c[0] + 1) / (c[1] + 1)
            change = (new-old)
            hq.append((-change, c))
        heapq.heapify(hq)
        while extraStudents > 0:
            _, c = heapq.heappop(hq)
            p, total = c[0], c[1]
            old_pass, old_total = c[0]+1, c[1]+1
            new_pass, new_total = old_pass + 1, old_total + 1
            new_change = (new_pass / new_total) - (old_pass / old_total)
            heapq.heappush(hq, (-new_change, [old_pass, old_total]))
            extraStudents -= 1
        total_avg = 0
        for h in hq:
            _, c = h
            avg_pass_ratio = c[0] / c[1]
            total_avg += avg_pass_ratio
        return total_avg / len(classes)
        