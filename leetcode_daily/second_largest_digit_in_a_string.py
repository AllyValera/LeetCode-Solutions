# Problem: [1796] Second Largest Digit in a String
# Link: https://leetcode.com/problems/second-largest-digit-in-a-string/
# Difficulty: Easy
# Topic: Strings

class Solution:
    def secondHighest(self, s: str) -> int:        
        numS = []

        for c in s:
            if c.isnumeric():
                if int(c) not in numS:
                    numS.append(int(c))
        
        sortedNum = sorted(numS)

        #print(sortedNum)

        sol = -1

        #print(len(sortedNum))

        if len(sortedNum) >= 2:
            #print("Greater than 2")
            sol = sortedNum[-2]
        
        return sol

# Time Complexity: O(n)
# The time it takes to search through the list and to sort the list is bound by 
# the number of unique digits (0-9, so max 10 digits). This makes those operations 
# have constant time 

# Space Complexity: O(1)
# The size of the newly created arrays are also bound by the number of unique digits

# ------------------------------------------------------------------------------

# Java Code
# class Solution {
#     public int secondHighest(String s) {
#         Set<Integer> seen = new HashSet<>();
#         Queue<Integer> maxheap = new PriorityQueue<>(Collections.reverseOrder());

#         for(char c : s.toCharArray()) {
#             if( Character.isDigit(c) ) {
#                 int digit = Character.getNumericValue(c);
#                 if(seen.contains(digit)) {
#                     continue;
#                 }

#                 seen.add(digit);
#                 maxheap.add(digit);
#             }
#         }

#         if(seen.size() <= 1) {
#             return -1;
#         }

#         maxheap.poll();
#         return maxheap.peek();
#     }
# }