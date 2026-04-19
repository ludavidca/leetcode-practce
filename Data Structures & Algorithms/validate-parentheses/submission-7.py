class Solution:
    def isValid(self, s: str) -> bool:
        brackets = {
            ")" : "(",
            "]" : "[",
            "}" : "{",
        }
        opp_brackets = []
        s = list(s)

        while len(s) > 0:
            if s[-1] in brackets.keys():
                opp_brackets.append(brackets[s[-1]])
                s.pop()
            elif s[-1] in brackets.values():
                if len(opp_brackets) == 0:
                    return False
                else:
                    if opp_brackets[-1] == s[-1]:
                        opp_brackets.pop()
                        s.pop()
                    else:
                        return False
        if len(opp_brackets) == 0:
            return True
        else:
            return False