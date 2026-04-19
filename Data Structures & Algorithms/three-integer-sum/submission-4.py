class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        return_nums = []
        nums.sort()

        for index, num in enumerate(nums):
            if num > 0:
                break
            
            if index > 0 and num == nums[index-1]:
                continue

            l, r = index + 1, len(nums) - 1
            while l < r:
                three_sum = nums[l] + nums[r] + num
                if three_sum > 0:
                    r -= 1
                elif three_sum < 0:
                    l += 1
                else:
                    return_nums.append([nums[l], nums[r], num])
                    l += 1
                    r -= 1
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1
        return return_nums
            