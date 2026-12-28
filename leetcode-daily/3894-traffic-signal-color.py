# Problem: [3894] Traffic Signal Color
# Link: https://leetcode.com/problems/traffic-signal-color/?envType=daily-question&envId=2026-12-28
# Difficulty: Easy
# Topic: String
# Time Complexity: O(1)
# Space Complexity: O(1)

class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return "Green"
        elif timer == 30:
            return "Orange"
        elif timer > 30 and timer <= 90:
            return "Red"
        
        return "Invalid"

# Time Complexity: O(1)
# We perform at most three constant-time comparisons.

# Space Complexity: O(1)
# We use no extra data structures and only return a fixed-length string.