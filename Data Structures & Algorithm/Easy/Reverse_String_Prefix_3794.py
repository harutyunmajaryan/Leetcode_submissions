class Solution(object):
    def reversePrefix(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: str
        """

        new_string = s[0:k][::-1] + s[k:]
        return new_string
