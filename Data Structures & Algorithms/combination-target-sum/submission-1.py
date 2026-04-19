class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        def contain_same_items(l, res):
            for item in res:
                if sorted(l) == sorted(item):
                    return True
            
            return False
        
        def helper(i: int, curr_comb: list[int], target: int, must_add: int):

            if sum(curr_comb) > target:
                return
            elif sum(curr_comb) == target:
                if not contain_same_items(curr_comb.copy(), res):
                    res.append(curr_comb.copy())
                return
            
            if i >= len(nums) or must_add >= len(nums):
                return


            #add curr num again
            curr_comb.append(nums[i])

            helper(i, curr_comb, target, 0)

            #add next num
            helper(i+1, curr_comb, target, 0)
            curr_comb.pop()

            helper(i+1, curr_comb, target, must_add+1)

            return
        
        res = []
        helper(0, [], target, 0)
        return res


