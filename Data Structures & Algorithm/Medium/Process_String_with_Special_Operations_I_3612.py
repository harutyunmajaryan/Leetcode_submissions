class Solution(object):
    def processStr(self, s):
        """
        :type s: str
        :rtype: str
        """

        """
        Go through each character in the string,
        if the character is just a letter, then append that letter to a new string called string
        if the character is #, then we double the string, so if the string is ab, it will becomes abab
        if the character is %, then we reverse the string, so if the string is ab, ti will becomes ba
        if the character is *, then we remove the last character from the string, so if the string is abcd, it will become abc
        return the final string after the operations.
        """

        string = ""
        for operator in s.lower():
            if 97 <= ord(operator) <= 122:
                string += operator
            elif operator == "#":
                string = string * 2
            elif operator == "%":
                string = string[::-1]
            elif operator == "*":
                string = string[0:(len(string) - 1)]
        
        return string
