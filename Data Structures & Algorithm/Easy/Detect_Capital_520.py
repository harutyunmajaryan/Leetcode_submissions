class Solution(object):
    def detectCapitalUse(self, word):
        """
        :type word: str
        :rtype: bool
        """

        """
        We create a new string by taking the first letter of word and making it campital.Next, we take the rest of the letters and make everything lower.
        However, if the word has all lower or capital letters, it is acceptable. If the word is equal to the string that we constructed, then return True(It is also acceptable)
        """
        
        string = word[0].upper() + word[1:].lower()
        if word == word.upper():
            return True
        elif word == word.lower():
            return True
        elif word == string:
            return True
        else:
            return False
