class Solution(object):
    def isPrefixOfWord(self, sentence, searchWord):
        """
        :type sentence: str
        :type searchWord: str
        :rtype: int
        """

        index = -1
        length = len(searchWord)

        for i, word in enumerate(sentence.split(), start = 1):
            if searchWord in word[0:length]:
                index = i
                break
        
        
        if index == -1:
            return -1
        else:
            return index
