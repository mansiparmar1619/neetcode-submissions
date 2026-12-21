class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit=0
        min_price=float('inf')
        for i in range(len(prices)):
            if prices[i]<min_price:
                min_price=prices[i]
            else:
                current_profit=prices[i]-min_price
                profit=max(current_profit,profit)
        return profit
        