class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = ['+','-','*','/']
        stack = []

        for c in tokens:
            if c in operators:
                int2 = stack.pop()
                int1 = stack.pop()
                if c == '+':
                    stack.append(int1+int2)
                elif c == '-':
                    stack.append(int1-int2)
                elif c == '*':
                    stack.append(int1*int2)
                elif c == '/':
                    stack.append(int(int1/int2))
            else:
                stack.append(int(c))

            print(stack)
        
        return stack[-1]