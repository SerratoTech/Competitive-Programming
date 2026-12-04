import heapq

class Solution:
    def minMeetingRooms(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda x: (x[0], x[1]))
        occupied_room_end_times = []

        for meeting_interval in intervals:
            if len(occupied_room_end_times) == 0:
                heapq.heappush(occupied_room_end_times, meeting_interval[1])
            else:
                meeting_start_time, meeting_end_time = meeting_interval
                next_available_room_time = occupied_room_end_times[0]

                if meeting_start_time < next_available_room_time:
                    heapq.heappush(occupied_room_end_times, meeting_end_time)
                else:
                    heapq.heapreplace(occupied_room_end_times, meeting_end_time)

        return len(occupied_room_end_times)