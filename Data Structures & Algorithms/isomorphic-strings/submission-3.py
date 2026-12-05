class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        d={}
        myset=set()
        for i in range(len(s)):
            if d.get(s[i]):
                if d[s[i]] != t[i]:
                    return False
            elif t[i] not in myset:
                d[s[i]] = t[i]
                myset.add(t[i])
            else:return False
        return True
