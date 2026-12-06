class Solution(object):
    def truncateSentence(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: str
        """

        word_array = []
        word = ""

        for i in range(0, len(s), 1):
            if i <= len(s) - 1:
                if s[i] == " ":
                    word_array.append(word)
                    word = ""  
                elif i == len(s) - 1:
                    word += s[len(s) - 1]
                    word_array.append(word)
                    break  
                else:
                    word += s[i]

        sentence = ""
        for i in range(k):
            sentence += word_array[i] + " "

        return sentence.strip()
