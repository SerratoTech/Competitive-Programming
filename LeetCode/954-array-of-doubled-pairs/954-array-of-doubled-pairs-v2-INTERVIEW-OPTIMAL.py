from typing import List
from collections import defaultdict

class Solution:
    def canReorderDoubled(self, arr: List[int]) -> bool:
        if sum(arr) % 3 != 0:
            return False

        number_dict = defaultdict(int)

        for num in arr:
            number_dict[abs(num)] += 1

        for num in sorted(number_dict):
            if number_dict[num] > number_dict[2 * num]:
                return False
            number_dict[2 * num] -= number_dict[num]
        return True

def main():
    s = Solution()

    arr = [4,-2,2,-4]
    print(f"{arr=}")
    result = s.canReorderDoubled(arr)
    print(f"{result=}")
    print()

    arr = [3,1,3,6]
    print(f"{arr=}")
    result = s.canReorderDoubled(arr)
    print(f"{result=}")
    print()

    arr = [2,4,0,0,8,1]
    print(f"{arr=}")
    result = s.canReorderDoubled(arr)
    print(f"{result=}")
    print()

if __name__ == '__main__':
    main()