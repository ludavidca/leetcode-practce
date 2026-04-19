class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        lastIndex = {}
        for i, c in enumerate(s):
            lastIndex[c] = i
        
        res = []
        cnt = 0
        next_max = float("-inf")
        for i, c in enumerate(s):
            next_max = max(lastIndex[c], next_max)
            cnt += 1

            if i == next_max:
                res.append(cnt)
                cnt = 0
        
        return res