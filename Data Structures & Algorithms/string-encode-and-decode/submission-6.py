class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            pre_str = str(len(s))+ ":"
            res += (pre_str + s)
        
        return res

    def decode(self, s: str) -> List[str]:
        res = []

        while s:
            splice = s.split(":")
            str_len = int(splice[0])
            decoded_str = s[len(splice[0])+1:len(splice[0])+str_len+1]
            res.append(decoded_str)
            s = s[len(splice[0])+str_len+1:]
        
        return res

