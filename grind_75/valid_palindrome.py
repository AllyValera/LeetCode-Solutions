# Problem: [0125] Valid Palindrome
# Link: https://leetcode.com/problems/valid-palindrome/
# Difficulty: Easy
# Topic: Strings

class Solution:
    def isPalindrome(self, s: str) -> bool:
        sLower = s.lower() # O(n)

        alNum = [] # O(n)

        for c in sLower: # O(n)
            if c.isalnum(): # O(1)
                alNum.append(c) # O(1)
        
        revAlNum = alNum[::-1] # O(n)

        return revAlNum == alNum # O(n)

# NOTE: Instead of concatenating each char to a string, append elements to a list. 
# This takes O(1) time instead of the O(n) time that concatenating to a string would 
# take (because Python and Java strings are immutable). This would make the total time 
# complexity is O(n) * O(1) = O(n).

# Time Complexity: O(n)

# Space Complexity: O(n)

# class Solution:
#     def isPalindrome(self, s: str) -> bool:
#         alNum = ""

#         for c in s:
#             if c.isalnum():
#                 alNum += c
            
#         lowercase = alNum.lower()

#         print("Lowercase: " + lowercase)

#         revLowercase = lowercase[::-1]

#         print("Rev lowercase: " + revLowercase)

#         return revLowercase == lowercase

# Time Complexity: O(n²)
# Python strings (str) are immutable. Because a string cannot be modified in place, 
# Python must allocate a new block of memory and copy the contents of both strings 
# over every time you use + or +=. As the string grows, each concatenation can take 
# up to O(n). Since the for loop runs n times, we get O(n) * O(n) = O(n²).

# Space Complexity: O(n)
# Three additional strings (nonAlNum, lowercase, and revLowercase) are created, 
# each of which can hold up to n characters. So, O(n) + O(n) + O(n) = O(3n) = O(n)  