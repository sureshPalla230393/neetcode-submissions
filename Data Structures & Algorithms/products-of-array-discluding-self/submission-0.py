from collections import Counter
import math
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        chs = [str(n) for n in nums]
        c = Counter(chs)
        if "0" in list(c.keys()) and c["0"]>1:
            return [0]*len(nums)
        nums2 = [int(ch) if ch!="0" else 1 for ch in chs]
        prod1 = math.prod(nums)
        prod2 = math.prod(nums2)
        l = []
        for i in nums:
            if i==0:
                l.append(int(prod2))
            else:
                l.append(int(prod1/i))
        return l


BigO = """
- chs -> Ot(n) and Os(n)
- c -> Ot(n) and Os(n)
- if -> Ot(1) and return Os(n)

- nums2 - Ot(n) and Os(n)
- prod1 -ot(1) and os(1)
- for - Ot(n) and os(1)
- l append - Ot(1) and Os(n)

total -> Ot(n) and Os(n)
"""





