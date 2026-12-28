class Solution(object):
    def removeTrailingZeros(self, num):
        """
        :type num: str
        :rtype: str
        """

        return num[::-1].lstrip("0")[::-1]
