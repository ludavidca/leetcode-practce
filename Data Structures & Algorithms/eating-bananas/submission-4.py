class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #amount of piles matter, and the individual amount in each pile matters too
        
        l, r = 1, max(piles)
        res = r

        while l <= r:
            k = l + (r-l)// 2
            
            total_time = 0
            for pile in piles:
                total_time += math.ceil(pile/k)
            
            if total_time > h:
                l = k+1
            else:
                r = k-1
                res = k

        return res




