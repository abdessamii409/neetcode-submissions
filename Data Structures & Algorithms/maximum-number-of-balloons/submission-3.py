class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        d={
            "b" : 1,
            "a" : 1,
            "l" : 2,
            "o" : 2,
            "n" : 1
        }
        n={}
        for char in text:
            if char in d:
                n[char]=n.get(char,0)+1
        if len(n) != 5: return 0
        nn=[]
        print(n)
        for i,v in n.items():
            print("v", i , v, v//d[i])
            nn.append(v//d[i])
        print(nn)
        return min(nn)