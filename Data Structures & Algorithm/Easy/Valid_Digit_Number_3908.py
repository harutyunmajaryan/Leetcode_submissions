class Solution(object):
    def validDigit(self, n, x):
        """
        :type n: int
        :type x: int
        :rtype: bool
        """

        n = str(n)
        x = str(x)

        if n[0] != x and x in n:
            return True
        else:
            return False
