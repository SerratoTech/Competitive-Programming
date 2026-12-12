import heapq

class Solution:
    def maximumUnits(self, boxTypes: list[list[int]], truckSize: int) -> int:
        heap = []

        for boxType in boxTypes:
            heapq.heappush(heap, (-boxType[1], boxType[0]))

        units_taken = 0
        while truckSize > 0 and len(heap) > 0:
            units_per_box, boxes = heapq.heappop(heap)
            units_per_box *= -1
            boxes_to_take = min(truckSize, boxes)
            units_taken += boxes_to_take * units_per_box
            truckSize -= boxes_to_take
        
        return units_taken