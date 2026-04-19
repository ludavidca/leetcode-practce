class Solution:
    def __init__(self):
        self.res = 0
    
    def climb(self, height, cur):
        if cur == height:
            self.res += 1
            return
        elif cur > height:
            return
            
        self.climb(height, cur + 1)
        self.climb(height, cur + 2)
        
        return
    
    def climbStairs(self, n: int) -> int:
        self.res = 0
        self.climb(n, 0)
        return self.res

            