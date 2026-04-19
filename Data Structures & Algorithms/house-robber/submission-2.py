class Solution:
    def rob(self, nums: List[int]) -> int:

        if len(nums) - 3 < 0:
            return max(nums)

        nums[len(nums)-3] += nums[len(nums)-1]
        for i in range(len(nums)-4,-1,-1):
            nums[i] += max(nums[i+2], nums[i+3])
        
        return max(nums[0], nums[1])