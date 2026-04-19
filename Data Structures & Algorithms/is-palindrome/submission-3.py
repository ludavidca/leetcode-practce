class Solution:
    def isPalindrome(self, s: str) -> bool:
        letters = "".join(x.lower() for x in filter(lambda x: x.isalnum(), s))
        
        
        for i in range(len(letters)//2):
            if letters[i] != letters[-(i+1)]:
                print(letters[i], letters[-i])
                return False
        
        return True