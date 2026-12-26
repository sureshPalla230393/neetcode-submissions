from collections import Counter, defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = defaultdict(list)
        for idx, s in enumerate(strs):
            key = frozenset(Counter(s).items())
            if seen[key]:
                seen[key].append(s)
            else:
                seen[key]=[s]

        return list(seen.values())

# Time complexity: O(n2) - n for enumerate and worst case n for counter.items 
# Space Complexity: O(n2) - n for seen and worst case n for each length of the values of that dict
        