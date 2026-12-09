class Solution(object):
    def isAcronym(self, words, s):
        """
        :type words: List[str]
        :type s: str
        :rtype: bool
        """

        string = ""
        for word in words:
            string += word[0]

        if string == s:
            return True
        else:
            return False
