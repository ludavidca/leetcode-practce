class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join(x.lower() for x in filter(lambda x: x.isalnum(), s))
        l, r = 0, len(s)-1

        while l<r:
            if s[l] == s[r]:
                l += 1
                r -= 1
            else:
                return False
        
        return True