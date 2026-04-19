class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        def helper(i, cur):
            res.append(cur.copy())            
            if i >= len(nums):
                return      
            

            seen = []
            for num_in in range(i, len(nums)):
                if nums[num_in] not in seen:
                    seen.append(nums[num_in])
                    cur.append(nums[num_in])
                    helper(num_in+1, cur)
                    cur.pop()

            return


        res = []
        helper(0, [])

        return res


        