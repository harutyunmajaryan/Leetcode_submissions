class Solution(object):
    def findWordsContaining(self, words, x):
        """
        :type words: List[str]
        :type x: str
        :rtype: List[int]
        """

        index_array = []
        for index, word in enumerate(words):
            if x in word:
                index_array.append(index)

        return index_array
