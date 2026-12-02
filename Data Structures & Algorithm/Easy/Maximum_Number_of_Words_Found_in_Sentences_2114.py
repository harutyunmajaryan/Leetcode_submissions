class Solution(object):
    def mostWordsFound(self, sentences):
        """
        :type sentences: List[str]
        :rtype: int
        """

        max_word_counter = 0

        for sentence in sentences:
            word_counter = 0
            for i in range(0, len(sentence), 1):
                if sentence[i] == " " or i == len(sentence) - 1:
                    word_counter += 1
                else:
                    continue

            if word_counter > max_word_counter:
                max_word_counter = word_counter 


        return max_word_counter
