class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if digits == "":
            return []
        res = []

        ref = defaultdict(list)
        char_num = ord("a")

        for i in range(2,10):
            if i in [7,9]:
                for _ in range(4):
                    ref[i].append(chr(char_num))
                    char_num += 1
            else:
                for _ in range(3):
                    ref[i].append(chr(char_num))
                    char_num += 1

        def backtrack(i, cur):
            if i == len(digits):
                res.append(cur.copy())
                return

            for alpha in ref[int(digits[i])]:
                cur.append(alpha)
                backtrack(i+1, cur)
                cur.pop()  
            
            return
        
        backtrack(0, [])
        formatted_res = []

        for l in res:
            comb = ""
            for i in l:
                comb+=i
            formatted_res.append(comb)
        
        return formatted_res

