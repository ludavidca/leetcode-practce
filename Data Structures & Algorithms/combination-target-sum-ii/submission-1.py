class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        def sorted_item_in_res(item, res):
            for l in res:
                if sorted(l) == sorted(item):
                    return True
            
            return False
        def helper(i: int, cur: list[int], target):
            print(cur)
            if sum(cur) == target:
                if not sorted_item_in_res(cur, res):
                    res.append(cur.copy())
                return
            elif i >= len(candidates):
                return
            
            for j in range(i, len(candidates)):
                cur.append(candidates[j])
                helper(j+1, cur, target)
                cur.pop()
            return
        res = []
        helper(0, [], target)
        return res
            

