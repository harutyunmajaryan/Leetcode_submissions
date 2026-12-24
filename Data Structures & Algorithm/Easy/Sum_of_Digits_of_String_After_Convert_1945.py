class Solution(object):
    def getLucky(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """

        char_map = {}
        for i in range(1, 27, 1):
            char_map[chr(96 + i)] = i


        number_string = ""
        for char in s:
            if char in char_map:
                number_string += str(char_map[char])

        for _ in range(k):
            total = 0
            for number in number_string:
                total += int(number)

            number_string = str(total)

        return int(number_string)
