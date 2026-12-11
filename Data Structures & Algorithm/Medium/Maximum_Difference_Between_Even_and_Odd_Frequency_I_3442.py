class Solution(object):
    def maxDifference(self, s):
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

        even_array = []
        odd_array = []
        for freq in char_map.values():
            if freq % 2 == 0:
                even_array.append(freq)
            else:
                odd_array.append(freq)

        max_odd = max(odd_array)
        min_even = min(even_array)

        return max_odd - min_even
