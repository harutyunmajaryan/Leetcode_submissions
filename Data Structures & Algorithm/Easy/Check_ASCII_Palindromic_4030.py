class Solution(object):
    def isPalindromic(self, s):
        """
        :type s: str
        :rtype: bool
        """

        binary_string = ""
        for char in s:
            binary_string += format(int(ord(char)), "b")
        
        print(binary_string)
        new_string = ""
        if binary_string.startswith("1"):
            new_string += binary_string[::-1] + "0"

        print(new_string[::-1])
        if new_string[::-1] == new_string:
            return True
        else:
            return False
