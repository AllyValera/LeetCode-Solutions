# Problem: [1929] Concatenation of Array
# Link: https://leetcode.com/problems/concatenation-of-array/description/?envType=problem-list-v2&envId=dsa-linear-shoal-array-i
# Difficulty: Easy
# Topic: Arrays

class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        return nums + nums

# Time Complexity: O(n)
# Goes through all elements to create the new list. That is
# 2n operations, which simplifies to O(n). This is because
# the constant 2 doesn't change the overall growth rate.

# Space Complexity: O(n)
# A new list of size 2n is created. This simplifies to O(n).

# ------------------------------------------------------------------------------

class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        sol = [0] * 2 * len(nums)

        for i in range(len(nums)):
            sol[i] = nums[i]
            sol[i + len(nums)] = nums[i]
        
        return sol

# Time Complexity: O(n)
# It takes O(2n) to initialize an array of size 2n because the array
# must create and initialize 2n elements, and it takes O(n) 
# to loop through each element in nums.

# Space Complexity: O(n)
# An array of size 2n is created. Constants are dropped when considering
# big O.

# ------------------------------------------------------------------------------

class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        # Modifies the existing list in place
        nums.extend(nums)

        return nums
    
# Time Complexity: O(n)
# Python must copy all n elements to append them to the list. 

# Space Complexity: O(n) 
# We add n additional elements to the existing list.