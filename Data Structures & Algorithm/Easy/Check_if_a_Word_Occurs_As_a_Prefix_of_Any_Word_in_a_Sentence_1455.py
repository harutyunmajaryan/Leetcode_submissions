class Solution(object):
    def isPrefixOfWord(self, sentence, searchWord):
        """
        :type sentence: str
        :type searchWord: str
        :rtype: int
        """

        """
           Split the words and iterate a word and index in the array. Check if a word starts with prefix,
           then take the index  break the loop.
           Return the index if it isnt null, otherwise return -1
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
