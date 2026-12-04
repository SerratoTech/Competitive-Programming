import heapq

class Solution:
    def minMeetingRooms(self, intervals: list[list[int]]) -> int:
        n = len(intervals)
        intervals.sort(key=lambda x: (x[0], x[1]))
        occupied_room_end_times = [intervals[0][1]]

        for i in range(1, n):
            meeting_start_time, meeting_end_time = intervals[i]
            next_available_room_time = occupied_room_end_times[0]

            if next_available_room_time <= meeting_start_time:
                heapq.heappop(occupied_room_end_times)

            heapq.heappush(occupied_room_end_times, meeting_end_time)

        return len(occupied_room_end_times)