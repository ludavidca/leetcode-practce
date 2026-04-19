class Solution:
    def findMin(self, nums: List[int]) -> int:
        l , r = 0 , len(nums)-1
        res = nums[0]

        while l <= r:
            k = l + (r-l) // 2

            if nums[k] >= res:
                l = k+1
            else:
                res = min(res, nums[k])
                r = k-1
                

        return res
