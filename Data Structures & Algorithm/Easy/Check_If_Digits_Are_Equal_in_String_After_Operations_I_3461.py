class Solution(object):
    def hasSameDigits(self, s):
        """
        :type s: str
        :rtype: bool
        """

        if len(s) == 2 and s[0] == s[1]:
            return True

        string = ""
        status = False

        for _ in range(len(s) - 1):
            for i in range(0, len(s), 1):
                if i + 1 <= len(s) - 1:
                    string += str((int(s[i]) + int(s[i + 1])) % 10)

            if len(string) == 2 and string[0] == string[1]:
                status = True
                break
            elif len(string) == 2 and string[0] != string[1]:
                status = False
                break
            else:
                s = ""
                s += string
                string = ""
                continue

        return status 
