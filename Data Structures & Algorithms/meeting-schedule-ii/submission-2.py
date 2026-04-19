"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0
        
        intervals.sort(key= lambda x: x.start)

        res = [[intervals[0]]] #List of days, which are a list of intervals themselves

        for interval in intervals[1:]:
            found = False
            for day_i in range(len(res)):
                if interval.end <= res[day_i][0].start:
                    res[day_i].insert(0, interval)
                    found = True
                    break
                elif interval.start >= res[day_i][-1].end:
                    res[day_i].append(interval)
                    found = True
                    break
                else:
                    for int_i in range(len(res[day_i]) - 1):
                        if res[day_i][int_i].end < interval.start and res[day_i][int_i+1].start > interval.end:
                            res[day_i].insert(int_i+1, interval)
                            found = True
                            break
            if not found:
                res.append([interval])
    
        print(list(list((interval.start, interval.end) for interval in day) for day in res))
        return len(res)