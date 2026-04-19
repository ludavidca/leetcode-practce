class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        alpha_count = [0] * 26

        for char in s:
            alpha_count[ord(char)-ord("a")] += 1
        
        for char in t:
            alpha_count[ord(char)-ord("a")] -= 1
        
        for cnt in alpha_count:
            if cnt != 0:
                return False
        
        return True