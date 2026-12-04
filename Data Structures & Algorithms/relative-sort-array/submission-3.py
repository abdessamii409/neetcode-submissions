class Solution:
    def relativeSortArray(self, arr1: List[int], arr2: List[int]) -> List[int]:
        res=[]
        s=set(arr2)
        d={}
        for i,v1 in enumerate(arr2):
            for j,v in enumerate(arr1):
                if v == v1:
                    res.append(v)
                elif (v not in s):
                    if i == 0:
                        d[v] = d.get(v,0) + 1
        d = dict(sorted(d.items()))
        for val,occ in d.items() :
            for i in range(occ):
                res.append(val)
        return res