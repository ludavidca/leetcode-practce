class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l, r = 0, 1
        res = 1

        while r < len(s):
            temp_res = 0
            char_to_check = Counter(s[l:r+1]).most_common(1)[0][0]
            count_k = k 

            print(l,r)

            for i in range(l, r+1):
                if s[i] == char_to_check:
                    temp_res += 1
                else:
                    temp_res += 1
                    count_k -= 1
                    
                if count_k < 0:
                    l += 1
                    temp_res -= 1
                    res = max(temp_res, res)
                    break
                    
            
            r += 1
            res = max(temp_res, res)
        return res
