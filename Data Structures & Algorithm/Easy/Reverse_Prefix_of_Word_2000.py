class Solution(object):
    def reversePrefix(self, word, ch):
        """
        :type word: str
        :type ch: str
        :rtype: str
        """

        string = ""
        index = 0
        for i, char in enumerate(word):
            if ch == char:
                index = i
                break

        string = word[0:(index + 1)][::-1] + word[(index + 1):]
        return string
