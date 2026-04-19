class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort() # [-4,-1,-1,-1,0,1,2]
        res = []

        for i in range(0, len(nums)):
            l, r = i+1, len(nums) - 1
            while l < r:
                total = nums[i] + nums[l] + nums[r]
                if total > 0:
                    r -= 1
                elif total < 0:
                    l += 1
                else:
                    res.append((nums[i], nums[l], nums[r]))
                    l += 1
                    r -= 1

        removed_duplicates_res = list(set(res))
        formatted_res = list(removed_duplicates_res)                
        formatted_res = [list(t) for t in formatted_res]
        print(formatted_res)
        return formatted_res              
