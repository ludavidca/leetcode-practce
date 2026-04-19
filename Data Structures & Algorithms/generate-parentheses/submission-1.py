class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        stack = []
        res = []

        def backtrack(count_open, count_closed):
            if n == count_open == count_closed:
                res.append("".join(stack))
                return 
            if count_open < n:
                stack.append("(")
                backtrack(count_open+1, count_closed)
                stack.pop()
            if count_closed < count_open:
                stack.append(")")
                backtrack(count_open, count_closed+1)
                stack.pop()
        
        backtrack(0,0)

        return res