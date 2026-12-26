from collections import Counter
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if nums:
          c = Counter(nums).most_common(1)
          if c[0][1]>1:
              return True
        return False