class Solution(object):
    def countAsterisks(self, s):
        """
        :type s: str
        :rtype: int
        """

        asteriks = 0
        total_asteriks = 0
        slashes = 0

        for char in s:
            if char == "|" and slashes == 0:
                slashes += 1
            elif char == "|" and slashes == 1:
                slashes = 0
                total_asteriks += asteriks
                asteriks = 0
            elif char == "*" and slashes == 0:
                asteriks += 1
        
        return total_asteriks + asteriks
