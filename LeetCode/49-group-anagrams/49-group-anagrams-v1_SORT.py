from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        grouped_anagrams : dict[str, list[str]] = defaultdict(list)
        get_anagram = lambda word: ''.join(sorted(word))

        for word in strs:
            anagram = get_anagram(word)
            grouped_anagrams[anagram].append(word)
        
        result = [words for anagrams, words in grouped_anagrams.items()]
        return result
        
