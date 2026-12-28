import re
class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1
        while l < r:
            if not s[l].isalnum():
                l += 1
            elif not s[r].isalnum():
                r -= 1
            else:
                if s[l].lower() != s[r].lower():
                    return False
                l += 1
                r -= 1
        return True
        
#BigO
"""
- time->re.sub - O(n), s.lower()- O(n), replace- O(n)- One after the other - so total - O(n)
- Space->s l,r -O(1)
"""