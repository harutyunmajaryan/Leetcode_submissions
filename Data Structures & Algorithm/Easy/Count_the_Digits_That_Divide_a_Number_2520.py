class Solution(object):
    def countDigits(self, num):
        """
        :type num: int
        :rtype: int
        """

        """
        We need to check if the digit of those numbers are divisble by the number itself, therefore we loop insie the string and make every char into digit that has int type adn if it satisifes the condition,
        then increment the counter and return the counter after the loop.
        """

        number = num
        num = str(num)

        counter = 0
        for digit in num:
            if number % int(digit) == 0:
                counter += 1

        return counter
