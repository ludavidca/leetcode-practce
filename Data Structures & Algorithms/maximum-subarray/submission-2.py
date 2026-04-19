class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_sum = float("-inf")
        cur = float("-inf")

        for n in nums:
            cur = max(0, cur)
            cur += n
            max_sum = max(max_sum, cur)
                    
        return max_sum
            