class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        returnArray = []
        while len(strs) > 0:
            tempArray = []
            toCheck = strs[0]
            tempArray.append(toCheck)
            strs.pop(0)
            cnt = 0
            for j in range(len(strs)):
                if sorted(toCheck) == sorted(strs[j-cnt]):
                    tempArray.append(strs[j-cnt])
                    strs.pop(j-cnt)
                    cnt+=1
            returnArray.append(tempArray)
        return returnArray 

            