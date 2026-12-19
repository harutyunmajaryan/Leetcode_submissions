class Solution(object):
    def alternateDigitSum(self, n):
        """
        :type n: int
        :rtype: int
        """
        
        """
        So we take digits as positive integers at even indecies, and negative at odd indecies, then we calcualte total by adding all these positive and negative integers
        """
        
        n = str(n)
        total = 0
        for i in range(0, len(n), 1):
            if i % 2 == 0:
                total += int(n[i])
            else:
                total += int(n[i]) * -1

        return total
