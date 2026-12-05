class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """

        output = ""
        word = ""
        for i in range(0, len(s), 1):
            if i <= len(s) - 1:
                if i == len(s) - 1:
                    word += s[len(s) - 1]
                    output += word[::-1]
                elif s[i] == " ":
                    output += word[::-1] + " "
                    word = ""
                else:
                    word += s[i]

        return output
