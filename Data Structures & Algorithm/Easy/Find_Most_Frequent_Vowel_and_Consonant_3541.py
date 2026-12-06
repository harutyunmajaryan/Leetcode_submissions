class Solution(object):
    def maxFreqSum(self, s):
        """
        :type s: str
        :rtype: int
        """

        consonant_map = {}
        vowel_map = {}
        vowels = ["a","e","o","u","i"]

        for char in s:
            if char in vowels and char not in vowel_map:
                vowel_map[char] = 1
            elif char in vowels and char in vowel_map:
                vowel_map[char] += 1
            elif char not in vowels and char not in consonant_map:
                consonant_map[char] = 1
            elif char not in vowels and char in consonant_map:
                consonant_map[char] += 1


        if not vowel_map:
            max_vowel_freq = 0
        else:
            max_vowel = max(vowel_map, key=vowel_map.get)
            max_vowel_freq = vowel_map[max_vowel]

        if not consonant_map:
            max_consonant_freq = 0
        else:
            max_consonant = max(consonant_map, key = consonant_map.get)
            max_consonant_freq = consonant_map[max_consonant] 

        return max_vowel_freq  + max_consonant_freq
