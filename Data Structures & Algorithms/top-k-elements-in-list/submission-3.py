class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}
        for i in nums:
            if d.get(i):
                d[i] += 1
            else:
                d[i] = 1
        return sorted(d, key=d.get, reverse=True)[:k]