class Solution(object):
    def arrayStringsAreEqual(self, word1, word2):
        """
        :type word1: List[str]
        :type word2: List[str]
        :rtype: bool
        """
        string1 = ""
        string2 = ""

        for item in word1:
            string1 += item

        for item in word2:
            string2 += item

        if string1 == string2:
            return True
        else:
            return False
