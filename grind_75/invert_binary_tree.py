# Problem: [0226] Invert Binary Tree
# Link: https://leetcode.com/problems/invert-binary-tree/
# Difficulty: Easy
# Topic: Binary Tree

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        if root != None:
            temp = root.left
            root.left = root.right
            root.right = temp
            self.invertTree(root.right)
            self.invertTree(root.left)
        
        return root
        
# Time Complexity: O(n)
# Each node is visited once

# Space Complexity: O(n)
# Space for the call stack
# Worst case is O(n) if the tree isn't balanced. In worst case (straight 
# line of nodes), the amount of functions calls on the call stack would be 
# equal to the amount of nodes because no function call would be able to be 
# popped off the call stack until the function call with the deepest node 
# has been completed.
# Balanced tree would be O(log n) because that is approximately the height