class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        max_stack = [] #[temp, index]
        res = [0] * len(temperatures)

        for i, t in enumerate(temperatures):
            while max_stack and max_stack[-1][0] < t:
                res[max_stack[-1][1]] = i - max_stack[-1][1] 
                max_stack.pop()
            print(max_stack)
            max_stack.append([t, i])
        
        return res