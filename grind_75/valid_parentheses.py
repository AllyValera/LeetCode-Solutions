# Problem: [0020] Valid Parentheses
# Link: https://leetcode.com/problems/valid-parentheses/
# Difficulty: Easy
# Topic: Stacks

from collections import deque

class Solution:
    def isValid(self, s: str) -> bool:
        stack = deque()

        for c in s:
            if c == "{" or c == "[" or c == "(":
                stack.append(c)
                continue

            prev = ""

            if stack:
                prev = stack[-1]
            else:
                return False

            if (c == "]" and prev == "[")\
            or (c == "}" and prev == "{")\
            or (c == ")" and prev == "("):
                stack.pop()
                continue
            else:
                return False

        return not stack

# Time Complexity: O(n)
# We iterate through each character in the string exactly once and perform constant
# time stack operations for each character.

# Space Complexity: O(n)
# In the worst case, all characters are added to the stack.

# ------------------------------------------------------------------------------

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for c in s:
            if c == "{" or c == "[" or c == "(":
                stack.append(c)
                continue

            prev = ""

            if stack:
                prev = stack[-1]
            else:
                return False

            if (c == "]" and prev == "[")\
            or (c == "}" and prev == "{")\
            or (c == ")" and prev == "("):
                stack.pop()
                continue
            else:
                return False

        return not stack

# ------------------------------------------------------------------------------

# Java Code
# class Solution {
#     public boolean isValid(String s) {
#         Deque<Character> opens = new ArrayDeque<>();
#         Map<Character, Character> closeToOpen = Map.of(
#             '}', '{',
#             ']', '[',
#             ')', '('
#         );

#         for(char c : s.toCharArray()) {
#             if(closeToOpen.containsKey(c)) {
#                 if(opens.isEmpty() || opens.peek() != closeToOpen.get(c)) {
#                     return false;
#                 }

#                 opens.pop();
#             }
#             else {
#                 opens.push(c);                
#             }
#         }

#         return opens.isEmpty();
#     }
# }