class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        currSets, subSets = [], []
        def helper(i, nums, currSets, subSets):
            if i >= len(nums):
                subSets.append(currSets.copy())
                return

            currSets.append(nums[i])
            helper(i+1, nums, currSets, subSets)
            currSets.pop()
            helper(i+1, nums, currSets, subSets)
        
        helper(0, nums, currSets, subSets)
        return subSets