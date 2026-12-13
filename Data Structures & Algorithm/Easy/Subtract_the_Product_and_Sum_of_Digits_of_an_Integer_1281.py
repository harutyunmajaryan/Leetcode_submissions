class Solution(object):
    def subtractProductAndSum(self, n):
        """
        :type n: int
        :rtype: int
        """

        product = 1
        total = 0
        for char in str(n):
            product *= int(char)
            total += int(char)

        return product - total
