from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        c = Counter(nums).most_common(k)
        result = []

        for a,_ in c:
            result.append(a)

        return result

# Time complexity: O(nlogk) - Counter n times, most_common - O(nlogk) and for loop k(avg) times -> O(n+nlogk+k)
# Space complexity: O(k) - Counter - num_keys*space_values = k*1 and result is k -> k+k = O(2k)