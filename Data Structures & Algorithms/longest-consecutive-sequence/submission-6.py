class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        res = 0

        for n in numSet:
            if (n-1) not in nums:
                temp_res = 1
                while (n + temp_res) in numSet:
                    temp_res += 1
                res = max(temp_res, res)
        
        return res