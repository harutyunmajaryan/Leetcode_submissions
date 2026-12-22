class Solution(object):
    def checkDivisibility(self, n):
        """
        :type n: int
        :rtype: bool
        """

        """
        Go through the number, calculate the sum of all digits, and calculate the product of all digits. 
        Finally, if the sum of total and product is divisible by the total number of characters, then return True, otherwise False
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
