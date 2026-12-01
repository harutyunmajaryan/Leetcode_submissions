class Solution(object):
    def interpret(self, command):
        """
        :type command: str
        :rtype: str
        """

        string = ""
        index = 0
        for i in range(index, len(command), 1):
            if i <= len(command):
                if command[i] == "(" and command[i+1] == ")":
                    string += "o"
                    index += 2
                else:
                    string += command[i]
            else:
                break

        new_string = ""
        index2 = 0
        for i in range(index2, len(string), 1):
            if i <= len(string):
                if string[i] == ")" or string[i] == "(":
                    index2 += 1
                    continue
                else:
                    new_string += string[i]

        return new_string
