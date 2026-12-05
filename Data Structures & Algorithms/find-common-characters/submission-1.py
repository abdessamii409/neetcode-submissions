class Solution:
    def commonChars(self, words: List[str]) -> List[str]:
        """if not words:
            return [""]
        prec=set(words[0])
        for j in range(1,len(words)):
            prec= set(words[j]).intersection(prec)
        return list(prec)"""
        d={}
        prec=set(words[0])
        for j in range(1,len(words)):
            prec= set(words[j]).intersection(prec)
            """for i in prec :
                d[i] = d.get(i,0) + 1"""
        
        m=[]
        for char in prec:
            l=[]
            for word in words:
                l.append(word.count(char))
            m.append(min(l))
        res=[]
        for i,char in enumerate(prec):
            res.extend([char]*m[i])
        return res