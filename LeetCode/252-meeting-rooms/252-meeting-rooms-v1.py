class Solution:
    def is_intersection(self, previous_interval, next_interval) -> bool:
        return next_interval[0] < previous_interval[1]

    def canAttendMeetings(self, intervals: list[list[int]]) -> bool:
        n = len(intervals)
        intervals.sort(key=lambda x: (x[0], x[1]))

        for i in range(1, n):
            if self.is_intersection(intervals[i - 1], intervals[i]):
                return False
        
        return True
