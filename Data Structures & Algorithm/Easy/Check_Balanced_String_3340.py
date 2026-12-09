class Solution(object):
    def isBalanced(self, num):
        """
        :type num: str
        :rtype: bool
        """

        odd_sum = 0
        even_sum = 0
        for i in range(0, len(num), 1):
            if i % 2 == 0:
                even_sum += int(num[i])
            else:
                odd_sum += int(num[i])
        
        if even_sum == odd_sum:
            return True
        else:
            return False
