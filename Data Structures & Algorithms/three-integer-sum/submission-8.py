class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        res = []

        for i, n1 in enumerate(nums):
            l, r = 0, len(nums) - 1

            while l < r:
                total = n1 + nums[l] + nums[r]
                if total == 0:
                    if i != l and i != r:
                        if not sorted([n1, nums[l], nums[r]]) in res:
                            res.append(sorted([n1, nums[l], nums[r]]))
                    l += 1
                elif total > 0:
                    r -= 1
                else:
                    l += 1
        
        return res