class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = [(temperatures[-1], len(temperatures)-1)] #List[Tuples] (temp, index)
        res = [0]

        for i in range(len(temperatures)-2, -1, -1):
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