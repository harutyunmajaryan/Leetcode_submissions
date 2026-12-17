class Solution(object):
    def findComplement(self, num):
        """
        :type num: int
        :rtype: int
        """

        binary_number = format(num, "b")
        new_binary = ""

        for char in binary_number:
            if char == "1":
                new_binary += "0"
            else:
                new_binary += "1"
        
        return int(new_binary, 2)
