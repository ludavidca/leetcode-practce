class Solution:
    def __init__(self):
        self.res = []

    def minCostClimbingStairs(self, cost: List[int]) -> int:
        
        def compute(i, cache={}):
            if i in cache:
                return cache[i]

            if i > len(cost)-1:
                return 0

            cache[i] = cost[i] + min(compute(i+1, cache), compute(i+2, cache))

            return cache[i]
         
        return min (compute(0), compute(1))