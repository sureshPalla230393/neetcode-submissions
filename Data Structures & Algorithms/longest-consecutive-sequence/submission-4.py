import math
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        largest_length = 1
        num_set = set(nums) # to get  O(1) for 'in' and 'not in' look ups

        for n in num_set:
            length = 1
            if (n-1) not in num_set:
                while(n+length) in num_set:
                    length+=1
            largest_length = max(largest_length, length)

        return largest_length








            


                


        