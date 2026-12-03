class Solution:
    def isValid(self, s: str) -> bool:
        if len(s)%2==1:
            return False
        d={
            '[':']',
            '(':')',
            '{':'}'
        }
        stack=[]
        for char in s:
            wasThere=False
            if char in d.keys():
                stack.append(char)
            else:
                if len(stack)==0:
                    return False
                if char!=d[stack.pop()]:
                    return False
                wasThere=True
        if wasThere==False or len(stack)!=0: return False
        return True
            
        