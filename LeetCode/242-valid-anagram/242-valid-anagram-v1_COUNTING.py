from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        n = len(s)

        if n != len(t):
            return False

        a, b = Counter(s), Counter(t)

        for key, count in a.items():
            if count != b[key]:
                return False
        
        return True
