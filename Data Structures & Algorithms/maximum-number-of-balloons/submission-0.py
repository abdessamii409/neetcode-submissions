class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        d={
            "b":1,
            "a":1,
            "l":2,
            "o":2,
            "n":1
        }
        d2={
            "b":0,
            "a":0,
            "l":0,
            "o":0,
            "n":0
        }
        for i in text:
            if i in d2:
                d2[i]+=1
        availables=[]
        for k,v in d2.items():
            availables.append(d2[k]//d[k])
        return min(availables)
                