class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        diff_dict = {} #index : difference
        for i in range(len(nums)):
            for key, val in diff_dict.items():
                if val == nums[i]:
                    return [key, i]

            diff_dict[i] = target - nums[i]
        
        