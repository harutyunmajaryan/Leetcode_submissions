class Solution(object):
    def countEven(self, num):
        """
        :type num: int
        :rtype: int
        """

        counter = 0
        for i in range(2, num + 1, 1):
            total = 0
            for char in str(i):
                total += int(char)

            if total % 2 == 0:
                counter += 1

        return counter
