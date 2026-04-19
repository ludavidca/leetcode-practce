class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        i = 0

        for i, n in enumerate(nums):
            # implement some pointers to try to get the sum == 0, ensure that we deal with duplicates correctly

            if i > 0 and nums[i-1] == nums[i]:
                continue

            l, r = i+1, len(nums) - 1
            while l < r:
                if l == i:
                    l += 1
                elif r == i:
                    r -= 1
                else:
                    total = nums[i] + nums[l] + nums[r]
                    if total == 0:
                        res.append([nums[i], nums[l], nums[r]])
                        l += 1
                        r -= 1
                        while l < r and nums[l-1] == nums[l]:
                            l += 1
                        while l < r and  nums[r+1] == nums[r]:
                            r -= 1
                    elif total < 0:
                        l += 1
                    else:
                        r -= 1
        return res
    