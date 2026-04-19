class Solution:
    def numDecodings(self, s: str) -> int:
        dp = {len(s): 1}


        for i in range(len(s)-1, -1, -1):
            if s[i] == "0":
                dp[i] = 0
            else:
                dp[i] = dp[i+1] 

            if i+1 < len(s) and (s[i] == "1" or s[i]=="2" and s[i+1] in "0123456"):
                dp[i] += dp[i+2]
        
        print(dp)
        return dp[0]
            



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