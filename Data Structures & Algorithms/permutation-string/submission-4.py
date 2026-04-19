class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        def get_count(s: str):
            res = {}
            for char in s:
                res[char] = 1+res.get(char, 0)

            return res

        if len(s2) < len(s1):
            return False

        s1_count = get_count(s1)
        for i in range(len(s2)-len(s1)+1):
            substring = s2[i:i+len(s1)]
            if get_count(substring) == s1_count:
                return True
        
        return False
