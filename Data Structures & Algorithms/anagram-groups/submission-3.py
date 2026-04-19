class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list) #sortedstring : list of anagrams

        for s in strs:
            res[str(sorted(s))].append(s)
        
        return [l for l in res.values()]