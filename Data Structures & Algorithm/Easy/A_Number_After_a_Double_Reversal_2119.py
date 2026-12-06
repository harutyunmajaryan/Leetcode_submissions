class Solution(object):
    def isSameAfterReversals(self, num):
        """
        :type num: int
        :rtype: bool
        """

        if num == 0:
            return True

        num = str(num)
        reversed_num = num[::-1]
        index = 0
        for char in reversed_num:
            if char == "0":
                index += 1
            else:
                break

        second_reversed_num = reversed_num[index:][::-1]
        if int(num) == int(second_reversed_num):
            return True
        else:
            return False
