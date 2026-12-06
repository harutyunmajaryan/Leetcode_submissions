class Solution(object):
    def maxDistinct(self, s):
        """
        :type s: str
        :rtype: int
        """
        counter = 0
        char_map = {}

        for char in s:
            if char not in char_map:
                char_map[char] = 1
                counter += 1

        return counter
