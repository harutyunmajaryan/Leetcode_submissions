class Solution(object):
    def isPowerOfThree(self, n):
        """
        :type n: int
        :rtype: bool
        """
        
        status = False

        if n <= 0:
            return False
        elif n == 1:
            return True
        else:
            d = 0
            while n % 3 == 0:
                n = n // 3
                if n == 1:
                    status = True

        return status
