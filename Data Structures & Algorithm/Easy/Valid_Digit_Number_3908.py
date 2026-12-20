class Solution(object):
    def validDigit(self, n, x):
        """
        :type n: int
        :type x: int
        :rtype: bool
        """

        """
        Convert n and x into sting and check if the number does not start with x and x is not in n, then return True, otherwise return False.
        """

        n = str(n)
        x = str(x)

        if n[0] != x and x in n:
            return True
        else:
            return False
