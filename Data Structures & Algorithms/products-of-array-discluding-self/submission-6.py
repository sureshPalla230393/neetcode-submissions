class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1]*len(nums)
        forward_pass = 1

        for i in range(len(nums)):
            res[i]=forward_pass
            forward_pass*=nums[i]

        backward_pass = 1

        for i in range(len(nums)-1,-1,-1):
            res[i]*=backward_pass
            backward_pass*=nums[i]

        return res
        






