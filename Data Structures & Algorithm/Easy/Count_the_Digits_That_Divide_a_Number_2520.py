class Solution(object):
    def countDigits(self, num):
        """
        :type num: int
        :rtype: int
        """

        number = num
        num = str(num)

        counter = 0
        for digit in num:
            if number % int(digit) == 0:
                counter += 1

        return counter
