class Solution:
    def isValid(self, s: str) -> bool:
        p_dict = {
            ")" : "(",
            ']' : "[",
            "}" : "{"
        }

        stack = []

        for c in s:
            if c in p_dict:
                #right, check stack
                if not stack or stack[-1] != p_dict[c]:
                    return False
                else:
                    stack.pop()
            else:
                stack.append(c)
        
        return not stack

        
        
        


