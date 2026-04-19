class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []

        def isPalidrome(s: str):
            l, r = 0, len(s) -1

            while l <= r:
                if s[l] == s[r]:
                    l += 1
                    r -= 1
                else:
                    return False
        
            return True

        #recursive function: 
        def dfs(i: int, cur: list[int]):
            print(cur, i)
            if i == len(s):
                if isPalidrome(cur[-1]):
                    res.append(cur)
                return

            if isPalidrome(cur[-1]):
                dfs(i+1, cur + [s[i]])
            
            cur[-1] += s[i]
            dfs(i+1, cur.copy())

            
        dfs(1, [s[0]])

        return res
                    