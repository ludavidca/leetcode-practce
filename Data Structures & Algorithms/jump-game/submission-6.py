class Solution:
    def canJump(self, nums: List[int]) -> bool:
        if len(nums) == 1:
            return True
        elif nums[0] == 0:
            return False
        
        l, r = 0, nums[0]

        while True:
            
            if r >= (len(nums)-1):
                return True
            else:
                oldl, oldr = l, r
                for i in range(l, r+1):
                    if (i + nums[i]) > r:
                        l, r = i, i + nums[i]
                        break
                if oldl == l and oldr == r:
                    return False
        