class Solution(object):
    def hammingWeight(self, n):
        """
        :type n: int
        :rtype: int
        """

        binary = format(n, "b")
        counter = 0
        for char in binary:
            if char == "1":
                counter += 1

        return counter
