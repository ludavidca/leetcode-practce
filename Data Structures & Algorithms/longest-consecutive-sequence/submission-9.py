class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        res = 0

        for num in nums:
            if (num-1) not in numSet:
                con = 1
                while num + 1 in numSet:
                    con += 1
                    num += 1
                
                res = max(con, res)
        
        return res
