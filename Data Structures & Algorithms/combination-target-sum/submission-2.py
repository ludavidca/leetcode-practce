class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        def helper(i: int, curr_comb: list[int], target: int):

            if sum(curr_comb) > target:
                return
            elif sum(curr_comb) == target:
                res.append(curr_comb.copy())
                return
            
            if i >= len(nums):
                return

            curr_comb.append(nums[i])
            helper(i, curr_comb, target)
            curr_comb.pop()

            helper(i+1, curr_comb, target)

            return
        
        res = []
        helper(0, [], target)
        return res


