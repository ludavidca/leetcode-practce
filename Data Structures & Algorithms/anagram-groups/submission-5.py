class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = {} # tuple of ints * 26 : list of words

        for s in strs:
            cnt = [0] * 26
            for c in s:
                i = ord(c) - ord("a")
                cnt[i] += 1

            cnt = tuple(cnt)

            if cnt not in res:
                res[cnt] = [s]
            else:
                res[cnt].append(s)
        
        return list(res.values())