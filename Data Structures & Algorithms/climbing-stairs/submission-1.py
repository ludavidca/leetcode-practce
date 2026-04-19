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
        test = [0,1]
        i = 0

        while i < n:
            tmp = test[1]
            test[1] = test[0] + test[1]
            test[0] = tmp
            i += 1
        
        return test[1]
            


            