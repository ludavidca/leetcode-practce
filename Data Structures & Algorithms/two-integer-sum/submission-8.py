class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {} # diff : index

        for i, num in enumerate(nums):
            diff = target - num
            print(seen.keys())
            if num in seen.keys():
                return [seen[num], i]
            else:
                seen[diff] = i
