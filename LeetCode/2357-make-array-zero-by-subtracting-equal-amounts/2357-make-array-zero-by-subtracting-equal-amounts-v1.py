class Solution:
    def minimumOperations(self, nums: list[int]) -> int:
        s = set(nums)
        n = len(s)
        return n - 1 if 0 in nums else n
