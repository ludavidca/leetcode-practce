class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []

        def dfs(cur_nums: List[int], cur_candidates: List[int]):
            if sum(cur_nums) > target:
                return
            elif sum(cur_nums) == target:
                res.append(cur_nums)
                return
            else:
                for i, num in enumerate(set(cur_candidates)):
                    temp_cur_nums = cur_nums.copy()
                    temp_cur_nums.append(num)
                    temp_candidates = cur_candidates.copy()
                    temp_candidates.remove(num)
                    temp_candidates = [c for c in temp_candidates if c >= num]
                    dfs(temp_cur_nums, temp_candidates)
        
        dfs([], candidates)

        return res
