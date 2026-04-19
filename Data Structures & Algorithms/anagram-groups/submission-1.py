class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = defaultdict(list) #listofstr: index

        for word in strs:
            alpha_list = [0]*26
            for char in word:
                alpha_list[ord(char) - ord("a")] += 1

            anagrams[tuple(alpha_list)].append(word)
        
        return list(anagrams.values())

