class Solution(object):
    def splitWordsBySeparator(self, words, separator):
        """
        :type words: List[str]
        :type separator: str
        :rtype: List[str]
        """

        array = []
        phrase = ""
        for word in words:
            if separator in word:
                for i in range(0, len(word), 1):
                    if i == len(word) - 1 and word[i] != separator:
                        phrase += word[i]
                        array.append(phrase)
                        phrase = ""
                    elif i == len(word) - 1 and word[i] == separator:
                        array.append(phrase)
                        phrase = ""

                    elif i < len(word) - 1:
                        if word[i] == separator:
                            array.append(phrase)
                            phrase = ""
                        else:
                            phrase += word[i]
            else:
                array.append(word)

        while "" in array:
            array.remove("")

        return array
