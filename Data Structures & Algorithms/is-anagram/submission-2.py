from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s = s.lower()
        t = t.lower()
        s_c = Counter(s)
        t_c = Counter(t)

        if s_c==t_c:
            return True
        return False      