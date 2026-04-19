class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for s in strs:
            char_array = [0] * 26
            for char in s:
                char_array[ord(char)- ord("a")] += 1
            res[tuple(char_array)].append(s)
        
        return res.values()