from functools import lru_cache

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        @lru_cache
        def inner(day, has_stock):
            if day == len(prices):
                return 0
            
            if has_stock:
                return max(
                    inner(day + 1, has_stock),
                    inner(day + 1, not has_stock) + prices[day]
                )
            else:
                return max(
                    inner(day + 1, has_stock),
                    inner(day + 1, not has_stock) - prices[day]
                )

        return inner(0, False)
