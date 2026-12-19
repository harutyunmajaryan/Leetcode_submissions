class Solution(object):
    def repeatedCharacter(self, s):
        """
        :type s: str
        :rtype: str
        """

        char_map = {}

        letter = ""
        for char in s:
            if char not in char_map:
                char_map[char] = 1
            else:
                char_map[char] += 1

            if char_map[char] == 2:
                letter = char
                break

        return char
