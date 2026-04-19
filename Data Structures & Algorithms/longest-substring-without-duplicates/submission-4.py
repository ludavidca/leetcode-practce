class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        l, r = 0, 0 

        while r < len(s):
            if s[r] not in s[l:r]:
                r += 1
                res = max(res, r-l)
            else:
                l += 1
        
        return res
