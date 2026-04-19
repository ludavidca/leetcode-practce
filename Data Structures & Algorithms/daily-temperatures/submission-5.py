class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = [] #List[Tuples] (temp, index)
        res = []

        for i in range(len(temperatures)-1, -1, -1):
            if not stack:
                stack.append((temperatures[i], i))
                res.append(0)
            else: # current stack[-1] <= temperatures[i]
                before = len(res)
                while stack:
                    if stack[-1][0] <= temperatures[i]:
                        stack.pop()
                    else:
                        res.append(stack[-1][1] - i)
                        stack.append((temperatures[i], i))
                        break
                
                if len(res) == before:
                    stack.append((temperatures[i], i))
                    res.append(0)

        res.reverse()

        return res