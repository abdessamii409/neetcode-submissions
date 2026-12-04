class Solution:
    def relativeSortArray(self, arr1: List[int], arr2: List[int]) -> List[int]:
        res = []
        d = {}

        for num in arr1:
            d[num] = d.get(num, 0) + 1

        for num in arr2:
            res.extend([num] * d[num])
            del d[num]

        for val, occ in sorted(d.items()):
            res.extend([val] * occ)

        return res