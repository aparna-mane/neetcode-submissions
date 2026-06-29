"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key=lambda x:x.start)
        mono_dec_stack = []
        for interval in intervals:
            if mono_dec_stack and mono_dec_stack[0]<=interval.start:
                heapq.heappop(mono_dec_stack)
            heapq.heappush(mono_dec_stack, interval.end)
        return len(mono_dec_stack)
        
