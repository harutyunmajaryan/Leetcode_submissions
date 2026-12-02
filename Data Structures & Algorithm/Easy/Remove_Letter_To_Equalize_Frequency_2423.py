class Solution(object):
    def equalFrequency(self, word):
        """
        :type word: str
        :rtype: bool
        """

        letter_map = {}
        for char in word:
            if char not in letter_map:
                letter_map[char] = 1
            else:
                letter_map[char] += 1

        max_key = max(letter_map, key=letter_map.get)
        max_frequency = letter_map[max_key]

        letter_map[max_key] -= 1
        if letter_map[max_key] == 0:
            del letter_map[max_key]

        remaining = list(letter_map.values())
        if len(remaining) == 0 or len(set(remaining)) == 1:
            return True

        letter_map[max_key] = max_frequency

        count = 0
        for val in letter_map.values():
            if val == 1:
                count += 1
            elif val != max_frequency:
                return False

        if count == 1 and len(letter_map) > 1:
            return True

        return False

