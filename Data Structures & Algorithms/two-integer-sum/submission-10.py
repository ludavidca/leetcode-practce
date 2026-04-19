class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        diff_dict = {} #diff: index (smaller)

        for i, n in enumerate(nums):
            if n not in diff_dict:
                diff = target - n
                diff_dict[diff] = i
            else:
                return [diff_dict[n], i]