class Solution(object):
    def isAdjacentDiffAtMostTwo(self, s):
        """
        :type s: str
        :rtype: bool
        """
        """
          So, we loop inside the chars of the string and check if the absolute difference between
          the current digit and the next digit is at most 2 which means that the abs diiference is <= 2
          then set the status to True otherwise set to False and break immmidietly because we have found
          a mismatch.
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
