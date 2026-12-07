class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        
        s = s.lower()
        current_ascii = 97
        new_string = ""

        for i in range(0, len(s), 1):
            if i + 1 <= len(s):
                if (97 <= ord(s[i]) <= 122):
                    current_ascii = ord(s[i])
                    new_string += s[i]
                    pass
                else:
                    if s[i].isdigit():
                        new_string += chr(current_ascii + int(s[i]))

        return new_string
