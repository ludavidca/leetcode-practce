class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        diff_hash = {}

        for i, num in enumerate(nums):
            diff = target - num
            if diff in diff_hash:
                return [diff_hash[diff], i]
        
            diff_hash[num] = i 
        

        
        
            