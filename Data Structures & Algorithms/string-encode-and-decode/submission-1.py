import random
class Solution:

    def encode(self, strs: List[str]) -> str:
        if strs:
            r = random.randint(0,9) 
            patt = "&"+str(r)+"&"
            # for loop and concate is O(n2)
            # for s in strs:
            #    enc_str+=patt+s 
            enc_str = str(r)+patt.join(strs)
        
            return enc_str
        return ""
        

    def decode(self, s: str) -> List[str]:
        if s:
            r = s[0]
            patt = "&"+r+"&"
            return s[1:].split(patt)
        return []

# Time Complexity : 
# Encode - O(n) - n - num of strs
# Decode - O(n) - n - split and slice n strs

# Space Complexity:
# Encode - O(n) - 'n'- enc_Strs 
# Decode - O(n) - slice create 1 list of n string