from typing import List
from collections import Counter

class Solution:
    def fourSumCount(self, nums1: List[int], nums2: List[int], nums3: List[int], nums4: List[int]) -> int:
        A = Counter(nums1)
        B = Counter(nums2)
        C = Counter(nums3)
        D = Counter(nums4)

        first_sum = Counter()
        result = 0

        for num1, count1 in A.items():
            for num2, count2 in B.items():
                first_sum[num1 + num2] += count1 * count2
        
        for num3, count3 in C.items():
            for num4, count4 in D.items():
                solutions = first_sum.get(-(num3 + num4), 0)
                result += (count3 * count4) * solutions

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