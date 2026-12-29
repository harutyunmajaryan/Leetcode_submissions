class Solution(object):
    def isSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        
        index = 0
        found = 0

        for char in s:
            for i in range(index, len(t)):
                if t[i] == char:
                    found += 1
                    index = i + 1
                    break
        
        if found == len(s):
            return True
        else:
            return False
