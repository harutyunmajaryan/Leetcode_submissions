class Solution(object):
    def defangIPaddr(self, address):
        """
        :type address: str
        :rtype: str
        """
 
        """
          Wherever you see dot in the string, just replace with [.]
        """

        new_IP = ""
        for char in address:
            if char != ".":
                new_IP += char
            else:
                new_IP += "[" + "." + "]"
        
        return new_IP
