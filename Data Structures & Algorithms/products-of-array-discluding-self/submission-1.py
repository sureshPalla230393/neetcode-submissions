import math
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        if nums.count(0)>1:
            return [0]*len(nums)

        prod1 = math.prod(nums)
        prod2 = math.prod([n if n!=0 else 1 for n in nums])
        l = []
        for i in nums:
            if i==0:
                l.append(prod2)
            else:
                l.append(int(prod1/i))
        return l


BigO = """
- chs -> Ot(n) and Os(n)
- c -> Ot(n) and Os(n)
- if -> Ot(1) and return Os(n)

- nums2 - Ot(n) and Os(n)
- prod1 -ot(n) and os(1)
- for - Ot(n) and os(1)
- l append - Ot(1) and Os(n)

total -> Ot(n) and Os(n)
"""





