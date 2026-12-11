class Solution(object):
    def maxDifference(self, s):
        """
        :type s: str
        :rtype: int
        """

        """
        So we find the frquency of each string and store in hashmao with their keys and values. 
        Then we loop in values and ignre the keys now. Store odds in odd_array and evens in even_array
        In order to maximise the output where the answer is freq(odd) - freq(even),
        it means we should take the odd as maximum and even as minimum.
        Finally, return the subtraction of odd - max.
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
