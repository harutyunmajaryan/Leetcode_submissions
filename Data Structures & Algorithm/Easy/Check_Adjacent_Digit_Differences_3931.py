class Solution(object):
    def isAdjacentDiffAtMostTwo(self, s):
        """
        :type s: str
        :rtype: bool
        """
        
        status = False
        for i in range(0, len(s), 1):
            if i + 1 <= len(s) - 1:
                if abs(int(s[i]) - int(s[i+1])) <= 2:
                    status = True
                else:
                    status = False
                    break

        return status
