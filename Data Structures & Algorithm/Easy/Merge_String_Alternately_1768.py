class Solution(object):
    def mergeAlternately(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: str
        """

        if len(word1) == len(word2):
            diff = len(word1)
        elif len(word1) > len(word2):
            diff = len(word1) - len(word2)
        else:
            diff = len(word2) - len(word1)


        new_string = "" 
        for char1, char2 in zip(word1, word2):
            new_string += char1
            new_string += char2

        if len(word1) > len(word2):
            new_string += word1[len(word2):]
        elif len(word1) < len(word2):
            new_string += word2[len(word1):]

        return new_string
