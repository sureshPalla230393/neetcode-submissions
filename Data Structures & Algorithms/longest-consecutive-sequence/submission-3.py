class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        n = sorted(nums)
        s =set()
        largest_length = 1
        largest_set = set()
        for i in range(len(n)-1):
            if n[i+1]-n[i]==1:
                s.add(n[i])
                s.add(n[i+1])
            elif n[i + 1] == n[i]:
                continue  
            else:
                if len(s) > largest_length:
                    largest_length = len(s)
                    largest_set = s
                s = set()

        if len(s) > largest_length:
            largest_length = len(s)
            largest_set = s

        print(largest_set)
        print(largest_length)
        return largest_length
                


        