class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        def backtrack(i, cur):
            if len(cur) == len(nums):
                res.append(cur.copy())
                return

            for j in range(len(nums)):
                if nums[j] not in cur:
                    cur.append(nums[j])
                    backtrack(i, cur)
                    cur.pop()
            
            return
        
        res = []
        backtrack(0, [])
        return res
