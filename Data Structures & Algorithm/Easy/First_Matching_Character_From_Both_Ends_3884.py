class Solution(object):
    def firstMatchingIndex(self, s):
        """
        :type s: str
        :rtype: int
        """
        index = -1
        for i in range(0, len(s), 1):
            if s[i] == s[len(s) - i - 1]:
                index = i
                break

        return index
