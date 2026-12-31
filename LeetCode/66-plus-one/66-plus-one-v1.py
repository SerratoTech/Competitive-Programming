class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        n = len(digits)

        idx = n - 1
        digits[idx] += 1

        while digits[idx] > 9 and idx > 0:
            digits[idx] = 0
            idx -= 1
            digits[idx] += 1

        if digits[0] > 9:
            digits[0] = 0
            digits = [1] + digits

        return digits
