class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        cnt = [0] *26
        for t in tasks:
            cnt[ord(t)-ord("A")] += 1
        other_max = -1

        max_cnt = max(cnt)
        for c in cnt:
            if c == max_cnt:
                other_max += 1
        
        output = (max_cnt-1)*(n+1)+1 + other_max
        
        return max(output, len(tasks))