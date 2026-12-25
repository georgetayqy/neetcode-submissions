class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # max profit when holding, max profit when not holding
        dp = [[0, 0] for i in range(len(prices) + 1)]
        
        for idx in range(len(prices) - 1, -1, -1):
            # max profit when holding
            # = max profit when still holding from the next day
            # and max profit when selling current day
            dp[idx][0] = max(
                dp[idx + 1][0],
                dp[idx + 1][1] + prices[idx]
            )

            # max profit when not holding
            # = max profit when still not holding from the next day
            # and max profit when buying the current day
            dp[idx][1] = max(
                dp[idx + 1][1],
                dp[idx + 1][0] - prices[idx]
            )
        
        # in the end, we want the max price we can get when not holding
        # since we have no stock at the start
        return dp[idx][1]
