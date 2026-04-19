class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_dict = {} #[difference, index]

        for i, n in enumerate(nums):
            if n in nums_dict:
                return [nums_dict[n], i]
            else:
                diff = target-n
                nums_dict[diff] = i
        
            