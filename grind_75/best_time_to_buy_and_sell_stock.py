# Problem: [0121] Best Time to Buy and Sell Stock
# Link: https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
# Difficulty: Easy
# Topic: Arrays, Kadane's Algorithm

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        maxP = 0
        minP = prices[0]

        for n in prices:
            if n < minP:
                minP = n
            
            temp = n - minP

            maxP = max(temp, maxP)
        
        return maxP
    
# Time Complexity: O(n)
# Iterates through the prices list once and performs constant time operations.

# Space Complexity: O(1)
# Uses a fixed number of variables.

# ------------------------------------------------------------------------------

# Java Code
# class Solution {
#     public int maxProfit(int[] prices) {
#         int maxProfit = 0;
#         int minCost = prices[0];

#         for(int price : prices) {
#             minCost = Math.min(minCost, price);

#             int currentProfit = price - minCost;
#             if(currentProfit > maxProfit) {
#                 maxProfit = currentProfit;
#             }
#         }

#         return maxProfit;
#     }
# }