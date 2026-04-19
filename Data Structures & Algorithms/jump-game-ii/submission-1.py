class Solution:
    def jump(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return 0
    
        l, r = 0, nums[0]
        res = 1

        while r < len(nums)-1 and l != r:
            max_forward = 0
            for i in range(l, r+1):
                if i + nums[i] >= max_forward:
                    l, r  = i, i + nums[i]
                    max_forward = i + nums[i]
            
            res += 1

        return res
        
