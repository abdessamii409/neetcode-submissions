class Solution:
    def minOperations(self, logs: List[str]) -> int:
        main=logs[0]
        s=0
        for l in logs:
            if l[0] != ".":
                s+=1
            elif l=="../" and s>0:
                s-=1
        return s