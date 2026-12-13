class Solution:
    def getOrder(self, tasks: list[list[int]]) -> list[int]:
        for i, t in enumerate(tasks):
            t.append(i)
        tasks.sort(key=lambda x : x[0])
        res, hq = [], []
        i, time = 0, tasks[0][0]
        while hq or i < len(tasks):
            while i < len(tasks) and time >= tasks[i][0]:
                heapq.heappush(hq, [tasks[i][1], tasks[i][2]])
                i += 1
            if not hq:
                time = tasks[i][0]
            else:
                procTime, index = heapq.heappop(hq)
                time += procTime
                res.append(index)
        return res
