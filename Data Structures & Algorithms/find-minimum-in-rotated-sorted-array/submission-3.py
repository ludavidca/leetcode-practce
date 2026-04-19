class Solution:
    def findMin(self, nums: List[int]) -> int:
        l , r = 0 , len(nums)-1
        res = nums[0]

        while l <= r:
            if nums[l] < nums[r]:
                res = min(res, nums[l])
                break

            k = l + (r-l)//2
            
            if nums[k] >= nums[l]:
                l = k + 1
                res = min(res, nums[k])
            else:
                r = k - 1
                res = min(res, nums[k])
        return res
