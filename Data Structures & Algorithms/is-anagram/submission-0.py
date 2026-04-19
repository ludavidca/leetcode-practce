class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) == 0 and len(t) == 0:
            return True
        elif len(s) == 0 or len(t) == 0:
            return False
        else:
            s, t = list(s), list(t) 
            s.sort()
            t.sort()      
            sstr = "".join(x for x in s)
            tstr = "".join(x for x in t)

            if sstr == tstr:
                return True
            else: 
                return False
