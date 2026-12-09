class MKAverage:

    def __init__(self, m: int, k: int):
        self.m = m
        self.k = k
        self.q = deque()
        self.low = SortedList()
        self.mid = SortedList()
        self.high = SortedList()
        self.mid_sum = 0
        

    def addElement(self, num: int) -> None:
        self.q.append(num)

        # insert into correct group
        if self.low and num <= self.low[-1]:
            self.low.add(num)
        elif self.high and num >= self.high[0]:
            self.high.add(num)
        else:
            self.mid.add(num)
            self.mid_sum += num

        # when len is greater than
        if len(self.q) > self.m:
            el = self.q.popleft()
            if self.low and el <= self.low[-1]:
                self.low.remove(el)
            elif self.high and el >= self.high[0]:
                self.high.remove(el)
            else:
                self.mid.remove(el)
                self.mid_sum -= el

        # rebalance
        if len(self.q) == self.m:
            self._rebalance()

    def _rebalance(self):
        # when low and high have too few elements
        while len(self.low) < self.k:
            x = self.mid.pop(0)
            self.mid_sum -= x
            self.low.add(x)
        while len(self.high) < self.k:
            x = self.mid.pop()
            self.mid_sum -= x
            self.high.add(x)
        # when low and high have extra elements
        while len(self.low) > self.k:
            x = self.low.pop()
            self.mid.add(x)
            self.mid_sum += x
        while len(self.high) > self.k:
            x = self.high.pop(0)
            self.mid.add(x)
            self.mid_sum += x

    def calculateMKAverage(self) -> int:
        if len(self.q) < self.m:
            return -1
        return self.mid_sum // len(self.mid)
        


# Your MKAverage object will be instantiated and called as such:
# obj = MKAverage(m, k)
# obj.addElement(num)
# param_2 = obj.calculateMKAverage()