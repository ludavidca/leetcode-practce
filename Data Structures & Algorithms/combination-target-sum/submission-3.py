class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def dfs(cur_list, cur_i):
            if sum(cur_list) > target:
                return
            elif sum(cur_list) == target:
                res.append(cur_list)
                return
            else:
                for i in range(cur_i, len(nums)):
                    temp = cur_list.copy()
                    temp.append(nums[i])
                    dfs(temp, i)
        
        dfs([], 0)

        return res
