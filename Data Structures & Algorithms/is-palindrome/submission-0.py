class Solution:
    def isPalindrome(self, s: str) -> bool:
        l,r=0,len(s)-1
        while l < r:
            while l < r and (s[l].isalnum()==False or s[r].isalnum()==False):
                if s[l].isalnum()==False:
                    l+=1
                if s[r].isalnum()==False:
                    r-=1
                if l >= r:
                    return True
            if s[l].lower() != s[r].lower():
                return False
            l+=1
            r-=1
        return True
            

        