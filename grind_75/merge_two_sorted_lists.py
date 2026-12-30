# Problem: [0021] Merge Two Sorted Lists
# Link: https://leetcode.com/problems/merge-two-sorted-lists/
# Difficulty: Easy
# Topic: Linked Lists

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        if not list1:
            return list2
        elif not list2:
            return list1

        temp = ListNode(-1)
        sol = temp

        while list1 and list2:
            if list2.val <= list1.val:
                #print("Val 2 is less than or equal to val 1")
                temp.next = list2
                #print(sol)
                list2 = list2.next
            elif list1.val < list2.val:
                # print("Val 1 is less than val 2")
                temp.next = list1
                #print(temp)
                list1 = list1.next
            
            # print("sol = sol.next")
            temp = temp.next

        if list1:
            temp.next = list1
        elif list2:
            temp.next = list2

        return sol.next

# Time Complexity: O(n+m)
# Each node in both linked lists is visited exactly once

# Space Complexity: O(n+m)
# This includes the merged output list, but auxiliary space is O(1) because only 
# one new node (-1) is created and the rest already exist

# ------------------------------------------------------------------------------

# Java Code
# class Solution {
#     public ListNode mergeTwoLists(ListNode list1, ListNode list2) {
#         ListNode start = new ListNode(-1);
#         ListNode curr = start;

#         while( list1 != null && list2 != null ){
#             if(list1.val <= list2.val) {
#                 curr.next = list1;
#                 curr = curr.next;
#                 list1 = list1.next;
#             }
#             else {
#                 curr.next = list2;
#                 curr = curr.next;
#                 list2 = list2.next;
#             }
#         }

#         if(list1 != null) {
#             curr.next = list1;
#         }
#         else {
#             curr.next = list2;
#         }

#         return start.next;
#     }
# }