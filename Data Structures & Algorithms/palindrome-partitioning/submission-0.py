def isPalindrome(word: str):
    l, r = 0, len(word)-1
    while l < r:
        if word[l] != word[r]:
            return False
        l += 1
        r -= 1

    return True

class Solution:


    def partition(self, s: str) -> List[List[str]]:
        def helper(curr_char: list[str], remain_c: str):
            if len(remain_c) == 0:
                res.append(curr_char)
                return 
            
            for i in range(1,len(remain_c)+1):
                if isPalindrome(remain_c[:i]):
                    next_remain_c = remain_c[i:]
                    next_curr_char = curr_char.copy()
                    next_curr_char.append(remain_c[:i])
                    helper(next_curr_char, next_remain_c)

        res = []
        helper([], s)
        return res