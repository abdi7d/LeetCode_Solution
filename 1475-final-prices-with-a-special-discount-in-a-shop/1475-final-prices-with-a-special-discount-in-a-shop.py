class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        ans = prices[:]
        stack = []  # indices waiting for their next <= price

        for i, price in enumerate(prices):
            while stack and prices[stack[-1]] >= price:
                ans[stack.pop()] -= price
            stack.append(i)

        return ans
