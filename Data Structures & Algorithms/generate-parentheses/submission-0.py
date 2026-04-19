class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        stack = []
        
        def backtrack(CountO, CountC):
            if CountO == CountC == n:
                res.append("".join(stack))
            if CountO < n:
                stack.append("(")
                backtrack(CountO+1, CountC)
                stack.pop()
            if CountC < CountO:
                stack.append(")")
                backtrack(CountO, CountC+1)
                stack.pop()

        backtrack(0,0)

        return res