import re
class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = re.sub(r"[^a-z0-9]","",s.lower())
        print(s)
        print(s[::-1])
        if s==s[::-1]:
            return True
        return False
        
#BigO
"""
- time->re.sub - O(n), s.lower()- O(n), replace- O(n)- One after the other - so total - O(n)
- Space->s -0(n) and s[::-1]-O(n)
"""