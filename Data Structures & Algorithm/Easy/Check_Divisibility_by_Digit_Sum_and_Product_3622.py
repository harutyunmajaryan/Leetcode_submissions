class Solution(object):
    def checkDivisibility(self, n):
        """
        :type n: int
        :rtype: bool
        """

        total = 0
        product = 1

        for char in str(n):
            total += int(char)
            product *= int(char)
        
        if n % (total + product) == 0:
            return True
        else:
            return False
