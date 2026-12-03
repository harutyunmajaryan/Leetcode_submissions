class Solution(object):
    def percentageLetter(self, s, letter):
        """
        :type s: str
        :type letter: str
        :rtype: int
        """
        freq = 0
        total = len(s)

        for char in s:
            if char == letter:
                freq += 1

        percentage = (freq * 100) / total
        return percentage

