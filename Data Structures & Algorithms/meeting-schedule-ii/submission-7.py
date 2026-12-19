"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if (len(intervals) <= 1):
            return len(intervals)
        

        openings = []
        ends = []

        for interval in intervals:
            openings.append(interval.start)
            ends.append(interval.end)
        
        openings.sort()
        ends.sort()
        res = 1
        cur = 0

        s,e = 0,0 
        while s < len(openings) and e < len(ends):
            if openings[s] < ends[e]:
                s += 1
                cur += 1
                res = max(res, cur)
            else:
                e += 1
                cur -= 1
            if e == len(ends) or s == len(openings):
                break
        
        
        return res
            
