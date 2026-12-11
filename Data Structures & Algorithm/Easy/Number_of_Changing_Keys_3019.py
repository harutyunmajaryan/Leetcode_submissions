class Solution(object):
    def countKeyChanges(self, s):
        """
        :type s: str
        :rtype: int
        """

        counter = 0
        for i in range(0, len(s), 1):
            if i + 1 <= len(s) - 1:
                if ord(s[i].lower()) != ord(s[i+1].lower()): 
                    counter += 1

        return counter
