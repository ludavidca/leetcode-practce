class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        diff_dict = {} #difference: index

        for i, n in enumerate(nums):
            diff = target - n
            if n not in diff_dict:
                diff_dict[diff] = i
            else:
                return [diff_dict[n], i]




