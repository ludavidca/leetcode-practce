class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if s == "":
            return 0
        l, r = 0, 1
        max_len = 1

        while r <= len(s):
            seen_char = []
            for i in range(l, r):
                char = s[i]
                if char in seen_char:
                    l += 1
                else:
                    seen_char.append(char)
            
            max_len = max(max_len, len(seen_char))
            r += 1
        
        return max_len