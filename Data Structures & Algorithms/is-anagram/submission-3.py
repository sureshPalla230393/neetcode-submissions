from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_c = Counter(ch.lower() for ch in s)
        t_c = Counter(ch.lower() for ch in t)

        if s_c==t_c:
            return True
        return False      