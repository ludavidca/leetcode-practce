class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        def count_char(string: str):
            char_cnt = {}

            for char in string:
                if char not in char_cnt:
                    char_cnt[char] = 1
                else:
                    char_cnt[char] += 1
            
            char_cnt = dict(sorted(char_cnt.items()))
            
            return char_cnt
        
        s_dict = count_char(s)
        t_dict = count_char(t)

        if s_dict == t_dict:
            return True
        else:
            return False
