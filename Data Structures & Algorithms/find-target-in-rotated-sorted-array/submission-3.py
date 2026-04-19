class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1
        pivot = l

        while l <= r:
            m = l + (r-l)//2
            if nums[m] >= nums[pivot]:
                l = m+1
            else:
                pivot = m
                r = m-1

        l, r = 0, len(nums) - 1
        while l <= r:
            m = l + (r-l)//2
            adj = m + pivot
            if adj >= len(nums):
                adj = adj - len(nums)
            
            if nums[adj] > target:
                r = m-1
            elif nums[adj] < target:
                l = m+1
            else:
                if adj >= 0:
                    return adj
                else:
                    return len(nums) + adj
        
        return -1