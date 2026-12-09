class Solution(object):
    def maxProfit(self, prices):
        if not prices:
            return 0

        min_price = float('inf')
        max_profit = 0

        for p in prices:
            if p < min_price:
                min_price = p
            elif p - min_price > max_profit:
                max_profit = p - min_price

        return max_profit
#Input
prices =[7,1,5,6,4,1]
s=Solution()
print(s.maxProfit(prices))