class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        
        res = []
        #hashmap of all the digits: letters

        map = {
            '2': 'abc',
            '3': 'def',
            '4': 'ghi',
            '5': 'jkl',
            '6': 'mno',
            '7': 'pqrs',
            '8': 'tuv',
            '9': 'wxyz'
        }

        #recursively iterate through digits, adding to a string
        def build(i, cur: str):
            if i == len(digits):
                res.append(cur)
                return
            
            for c in map[digits[i]]:
                build(i+1, cur+c)
        
        build(0, "")

        return res