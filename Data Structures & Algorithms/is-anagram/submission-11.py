class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        cnts = [0] * 26

        for c in s:
            i = ord(c) - ord("a")
            cnts[i] += 1

        for c in t:
            i = ord(c) - ord("a")
            cnts[i] -= 1 

        for cnt in cnts:
            if cnt != 0:
                return False
        
        return True