class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = [] #maximums, ones on the top should be the smallest, also saved as [num, index]
        res = []

        for i in range(len(temperatures)-1, -1, -1):
            temp = temperatures[i]
            if not stack:
                stack.append((temp, i))
                res.append(0)
            else:
                while stack and temp >= stack[-1][0]:
                    stack.pop()
                if not stack:
                    stack.append((temp, i))
                    res.append(0)
                else:
                    res.append(stack[-1][1] - i)
                    stack.append((temp, i))
        res.reverse()
        
        return res