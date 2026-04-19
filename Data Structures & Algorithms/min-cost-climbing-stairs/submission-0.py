class Solution:
    def __init__(self):
        self.res = []

    def minCostClimbingStairs(self, cost: List[int]) -> int:
        
        def compute(price, i):
            if i > len(cost)-1:
                self.res.append(price)
                return

            compute(price + cost[i], i+1)
            compute(price + cost[i], i+2)
            
            return
        
        compute(0, 1)
        compute(0, 0)
        
        return(min(self.res))