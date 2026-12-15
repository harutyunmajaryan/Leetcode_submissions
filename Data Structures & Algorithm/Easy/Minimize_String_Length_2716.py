class Solution(object):
    def minimizedStringLength(self, s):
        """
        :type s: str
        :rtype: int
        """

        char_map = {}
        for char in s:
            if char not in char_map:
                char_map[char] = 1
            else:
                char_map[char] += 1

        return len(char_map)
