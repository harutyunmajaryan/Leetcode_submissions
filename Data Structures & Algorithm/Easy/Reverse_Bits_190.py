class Solution(object):
    def reverseBits(self, n):
        """
        :type n: int
        :rtype: int
        """

        binary = format(n, "032b")
        reversed_binary = binary[::-1]
        integer = int(reversed_binary, 2)
        return integer
