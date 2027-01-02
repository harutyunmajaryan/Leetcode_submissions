class Solution(object):
    def processStr(self, s):
        """
        :type s: str
        :rtype: str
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
