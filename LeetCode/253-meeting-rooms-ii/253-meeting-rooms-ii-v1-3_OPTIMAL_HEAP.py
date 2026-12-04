import heapq

class Solution:
    def minMeetingRooms(self, intervals: list[list[int]]) -> int:
        occupied_room_end_times = []

        for meeting_start_time, meeting_end_time in sorted(intervals):
            if occupied_room_end_times:
                next_available_room_time = occupied_room_end_times[0]

                if next_available_room_time <= meeting_start_time:
                    heapq.heappop(occupied_room_end_times)

            heapq.heappush(occupied_room_end_times, meeting_end_time)

        return len(occupied_room_end_times)