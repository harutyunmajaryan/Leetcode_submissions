class Solution(object):
    def canBeTypedWords(self, text, brokenLetters):
        """
        :type text: str
        :type brokenLetters: str
        :rtype: int
        """
        word = ""
        word_list = []
        broken_letter_list = []
        text = text.strip() + " "

        for i in range(0, len(text), 1):
            if text[i] == " ":
                word_list.append(word)
                word = ""
            else:
                word += text[i]

        for letter in brokenLetters:
            broken_letter_list.append(letter)

        for letter in broken_letter_list:
            for word in word_list[:]:
                if letter in word:
                    word_list.remove(word)
                else:
                    continue    



        return len(word_list)
