class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_vol = 0

        l, r = 0, len(heights)-1

        while l < r:
            low_height = min(heights[l], heights[r])
            area = low_height * (r-l)
            if area > max_vol:
                max_vol = area
            if low_height == heights[l]:
                l += 1
            elif low_height == heights[r]:
                r -= 1

        return max_vol
            
            