class Solution(object):
    def checkString(self, s):
        """
        :type s: str
        :rtype: bool
        """

#Lets understand -> so basically we need to check if the current letter is AND the following letter is a or b then we are fine 
#However, if the current letter is b, the only following letter must be b and not a because a should never appear after b.
#If either one of the condiiton above meets then we need to set the status to True or 1 otherwise we set to False and immidietly break the for loop.
#There is one edge case, when the length of string can be 1, in that case the char can be both a or b, either of the cases we should return to True, otherwise the status
        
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
