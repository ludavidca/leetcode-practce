class Solution:
    def maxArea(self, heights: List[int]) -> int:
        vol = 0

        l, r = 0, len(heights) - 1

        while l < r:
            curr_vol = min(heights[l], heights[r]) * (r-l)
            vol = max(vol, curr_vol)

            if heights[l] > heights[r]:
                r -= 1
            else:
                l += 1

        
        return vol
            
