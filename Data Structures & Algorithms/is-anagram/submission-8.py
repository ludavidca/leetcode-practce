class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        alpha_count = [0] * 26

        for i in range(len(s)):
            alpha_count[ord(s[i])-ord("a")] += 1
            alpha_count[ord(t[i])-ord("a")] -= 1
        
        for cnt in alpha_count:
            if cnt != 0:
                return False
        
        return True