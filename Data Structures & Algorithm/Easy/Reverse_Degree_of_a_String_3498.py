class Solution(object):
    def reverseDegree(self, s):
        """
        :type s: str
        :rtype: int
        """

        char_map = {}
        index = 0
        for i in range(1, 27, 1):
            char_map[chr(122 - index)] = i
            index += 1

        product = 1
        total = 0

        for i in range(0, len(s), 1):
            if i <= len(s) - 1:
                product = char_map[s[i]] * (i + 1)
                total += product

        return total
