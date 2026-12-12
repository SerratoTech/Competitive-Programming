class Solution:
    def maximumUnits(self, boxTypes: list[list[int]], truckSize: int) -> int:
        boxTypes.sort(key=lambda x: x[1], reverse=True)

        units_taken = 0

        for boxes, units_per_box in boxTypes:
            boxes_to_take = min(truckSize, boxes)

            if boxes_to_take == 0:
                break

            units_taken += boxes_to_take * units_per_box
            truckSize -= boxes_to_take

        return units_taken
