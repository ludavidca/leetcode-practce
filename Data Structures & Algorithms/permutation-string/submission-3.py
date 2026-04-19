class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False

        for i in range(len(s2)-len(s1)+1):
            substring = s2[i:i+len(s1)]
            print(substring)
            if Counter(substring) == Counter(s1):
                print(Counter(substring))
                print(Counter(s1))
                return True
        
        return False
