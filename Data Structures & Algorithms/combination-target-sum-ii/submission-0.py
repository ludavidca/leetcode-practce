class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        def sorted_item_in_res(item, res):
            for l in res:
                if sorted(l) == sorted(item):
                    return True
            
            return False
        def helper(i: int, cur: list[int], target):
            if sum(cur) == target:
                if not sorted_item_in_res(cur, res):
                    res.append(cur.copy())
                return
            elif i >= len(candidates):
                return
            
            cur.append(candidates[i])
            helper(i+1, cur, target)
            cur.pop()

            helper(i+1, cur, target)

            return
        res = []
        helper(0, [], target)
        return res
            

