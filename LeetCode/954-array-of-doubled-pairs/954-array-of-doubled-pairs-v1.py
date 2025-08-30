from typing import List
from collections import defaultdict

class Solution:
    def canReorderDoubled(self, arr: List[int]) -> bool:
        arr.sort()
        number_dict = defaultdict(int)

        for num in arr:
            number_dict[num] += 1

        for num in arr:
            if num in number_dict and 2 * num in number_dict:
                number_dict[num] -= 1
                if number_dict.get(num, 0) == 0:
                    number_dict.pop(num)

                number_dict[2 * num] -= 1
                if number_dict.get(2 * num, 0) == 0:
                    number_dict.pop(2 * num)
        
        return len(number_dict) == 0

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