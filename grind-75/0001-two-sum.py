# Problem: [0001] Two Sum
# Link: https://leetcode.com/problems/two-sum/
# Difficulty: Easy
# Topic: Arrays, Hash Tables
# Time Complexity: O(n)
# Space Complexity: O(n)

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        temp = {}

        for i, n in enumerate(nums):
            diff = target - n

            if n in temp:
                return [temp[n], i]

            temp[diff] = i

# Time Complexity: O(n)
# We traverse the list containing n elements only once. Each lookup in the 
# table costs only O(1) time.

# Space Complexity: O(n)
# The extra space required depends on the number of items stored in the hash 
# table, which stores at most n elements.

# Notes
# Python dictionaries use hash tables (like a HashMap in Java), which uses a 
# hash function to determine where keys are stored rather than having to search 
# through each element one by one. This means O(1) lookup, insertion, and 
# deletion on average. Collisions can happen, but are not frequent enough to 
# impact this.

# ------------------------------------------------------------------------------
# Java Code
# class Solution {
#     public int[] twoSum(int[] nums, int target) {
#         Map<Integer, Integer> AddendToIndex = new HashMap<>();
#         for(int i = 0; i < nums.length; i++) {
#             if (AddendToIndex.containsKey(nums[i])) {
#                 return new int[]{i, AddendToIndex.get(nums[i])};
#             }

#             AddendToIndex.put(target-nums[i], i);
#         }

#         return new int[]{};
#     }
# }