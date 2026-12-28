class Solution:
    def isPalindrome(self, s: str) -> bool:
        text = ''.join(filter(lambda x: x.isalnum(), s.lower()))
        l, r = 0, len(text) - 1

        while l < r:
            if text[l] != text[r]:
                return False
            l += 1
            r -= 1
        
        return True