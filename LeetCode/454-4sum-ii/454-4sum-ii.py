from typing import List
from collections import Counter

class Solution:
    def fourSumCount(self, nums1: List[int], nums2: List[int], nums3: List[int], nums4: List[int]) -> int:
        first_sum = Counter()
        result = 0

        for a in nums1:
            for b in nums2:
                first_sum[a + b] += 1

        for c in nums3:
            for d in nums4:
                if -(c + d) in first_sum:
                    result += first_sum[-(c + d)]

        return result

def main():
    s = Solution()

    nums1 = [1,2]
    nums2 = [-2,-1]
    nums3 = [-1,2]
    nums4 = [0,2]
    result = s.fourSumCount(nums1, nums2, nums3, nums4)
    print(f"{result=}")

if __name__ == '__main__':
    main()