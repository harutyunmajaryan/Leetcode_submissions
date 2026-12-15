class Solution(object):
    def removeZeros(self, n):
        """
        :type n: int
        :rtype: int
        """ 

        string = ""
        for num in str(n):
            if num == "0":
                pass
            else:
                string += num

        return int(string)
