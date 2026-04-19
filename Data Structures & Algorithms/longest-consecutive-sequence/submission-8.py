class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        res = 0

        for i in range(len(nums)):
            if (nums[i]-1) not in nums:
                num = nums[i]
                temp_res = 0
                while num in nums:
                    temp_res += 1
                    num += 1
                
                res = max(temp_res, res)
        
        return res
            
            
        