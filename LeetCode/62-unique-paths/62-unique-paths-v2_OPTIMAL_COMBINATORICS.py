import math


class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        return math.comb(m + n - 2, m - 1)


# Every path from the top-left corner to the bottom-right uses the same steps,
# only in a different order: m - 1 down and n - 1 right. For m = 3 and n = 2
# that is 2 downs and 1 right, three steps in all:
#
#     (m - 1) + (n - 1) = m + n - 2 = 3
#
#     S → ·          S   ·          S   ·
#         ↓          ↓              ↓
#     ·   ·          ·   ·          · → ·
#         ↓          ↓                  ↓
#     ·   E          · → E          ·   E
#
#     right,         down,          down,
#     down,          down,          right,
#     down           right          down
#
# A path is fixed once we choose which of the m + n - 2 steps go down. The
# rest go right. The number of ways to choose those m - 1 positions is the
# binomial coefficient
#
#     C(m + n - 2, m - 1) = (m + n - 2)! / ((m - 1)! * (n - 1)!).
#
# Here that is C(3, 2) = 3. Choosing the right steps instead, C(3, 1), gives
# the same count.
#
# math.comb(n, k) evaluates that coefficient. It takes two non-negative
# integers: n items to choose from, and k items to choose, with no regard to
# order and no repetition. It returns n! / (k! * (n - k)!), or 0 when k > n.
# The call passes the step count first and the down-steps second:
#
#     math.comb(m + n - 2, m - 1)
