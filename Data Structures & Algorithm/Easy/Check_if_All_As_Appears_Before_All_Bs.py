class Solution(object):
    def checkString(self, s):
        """
        :type s: str
        :rtype: bool
        """
        status = False
        for i in range(0, len(s), 1):
            if i + 1 <= len(s) - 1:  
                if s[i] == "a" and (s[i + 1] == "a" or s[i + 1] == "b"):
                    status = True
                    pass
                elif s[i] == "b" and s[i + 1] == "b":
                    status = True
                    pass
                else:
                    status = False
                    break

        if len(s) == 1:
            status = True
        return status
