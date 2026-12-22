class Solution(object):
    def isSameAfterReversals(self, num):
        """
        :type num: int
        :rtype: bool
        """
        
        """
        So we need to reversed the string and check if the new string starts with 0 or 0s. 
        If yes we are going to apply for loop to remove all 0 and craete a new string then reverse again. 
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
