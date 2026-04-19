class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        cnt = defaultdict(int)
        for i in range(len(s)):
            cnt[s[i]] += 1
            cnt[t[i]] -= 1
        
        for val in cnt.values():
            if val != 0:
                return False
        
        return True