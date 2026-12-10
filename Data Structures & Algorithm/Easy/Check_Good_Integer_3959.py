class Solution(object):
    def checkGoodInteger(self, n):
        """
        :type n: int
        :rtype: bool
        """

        """
        """

        n = str(n)
        digitSum = 0
        squareSum = 0

        for char in n:
            digitSum += int(char)
            squareSum += pow(int(char), 2)

        if squareSum - digitSum >= 50:
            return True
        else:
            return False
