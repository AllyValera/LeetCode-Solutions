# Problem: [0278] First Bad Version
# Link: https://leetcode.com/problems/first-bad-version/
# Difficulty: Easy
# Topic: Binary Search

# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        low = 1
        high = n
        prevBad = -1

        while (low <= high):
            mid = (low + high) // 2

            if isBadVersion(mid):
                prevBad = mid
                high = mid - 1
            elif not isBadVersion(mid):
                low = mid + 1
        
        return prevBad

# Time Complexity: O(log n)
# With each comparison, binary search eliminates half of the remaining elements.

# Space Complexity: O(1)