class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        N = len(prices)
        res = prices
        stack = []
        for i in range(N):
            while stack and prices[stack[-1]] >= prices[i]:
                idx = stack.pop()
                discount = prices[idx] - prices[i]
                res[idx] = discount
            stack.append(i)
        return res
        