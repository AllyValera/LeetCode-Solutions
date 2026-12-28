# Problem: [1929] Concatenation of Array
# Link: https://leetcode.com/problems/concatenation-of-array/description/?envType=problem-list-v2&envId=dsa-linear-shoal-array-i
# Difficulty: Easy
# Topic: Arrays
# Time Complexity: O(n)
# Space Complexity: O(n)

class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        return nums + nums

# Time Complexity: O(n)
# Goes through all elements to create the new list. That is
# 2n operations, which simplifies to O(n). This is because
# the constant 2 doesn't change the overall growth rate.

# Space Complexity: O(n)
# A new list of size 2n is created. This simplifies to O(n).