class Solution:
    def numDecodings(self, s: str) -> int:
        self.res = 0


        def helper(i):
            if i == len(s):
                self.res += 1
                return
            elif s[i] == "0":
                return

            if int(s[i:i+2]) == 0:
                return
            elif 10 <= int(s[i:i+2]) <= 26:
                helper(i+1)
                helper(i+2)
            else: 
                helper(i+1)

        helper(0)

        return self.res




#         if int(s[0]) == 0:
#             return 0

#         res = 1
                
#         for i in range(len(s)-1):
#             if 10 <= int(s[i:i+2]) <= 26 and "0" not in s[i:i+2]:
#                 res += 1
#             elif int(s[i:i+2]) == 0:
#                 return 0
#             elif s[i] == "0":
#                 res -= 1
        
#         return res
# \