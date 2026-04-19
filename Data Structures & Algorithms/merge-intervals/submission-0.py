class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda x: (x[0], x[1]))
        
        cnt = 0
        for i in range(len(intervals)-1):
            if intervals[i-cnt][1] >= intervals[i+1-cnt][0]:
                new_end = intervals.pop(i+1-cnt)[1]
                print(new_end, intervals[i-cnt][1])
                if new_end > intervals[i-cnt][1]:
                    print("us")
                    intervals[i-cnt][1] = new_end
                    print(intervals)
                cnt += 1

        
        return intervals