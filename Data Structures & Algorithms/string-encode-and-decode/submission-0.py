class Solution:

    def encode(self, strs: List[str]) -> str:
        result=""
        for s in strs:
            result+=str(len(s))+"#"+s
        return result
    def decode(self, s: str) -> List[str]:
        strs=[]
        i=0
        while i < len(s):
            num=[]
            while s[i]!="#" :
                num.append(s[i])
                i+=1
            
            word=""
            length=int("".join(num))
            for j in range(i+1,length+i+1):
                word+=s[j]
            strs.append(word)
            i+=length+1
        return strs
            
