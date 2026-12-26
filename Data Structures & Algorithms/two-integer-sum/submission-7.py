class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ## Think in terms of complements

        seen = {}

        for idx,i in enumerate(nums):
            complement = target-i
            if complement not in seen:
                seen[i]=idx
            else:
                return [seen[complement],idx]