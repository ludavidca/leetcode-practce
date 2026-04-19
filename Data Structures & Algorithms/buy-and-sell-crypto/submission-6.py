class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1
        res = 0

        while r < len(prices):
            if prices[r] < prices[l]:
                l += 1
            else:
                diff = prices[r] - prices[l]
                res = max(diff, res)
                r += 1
            print(l, r)
        return res