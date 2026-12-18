class Solution(object):
    def capitalizeTitle(self, title):
        """
        :type title: str
        :rtype: str
        """
        
        new_title = ""
        new_word = ""
        for word in title.lower().split():
            if len(word) > 2:
                new_word = word[0].upper() + word[1:].lower()
                new_title += new_word
                new_title += " "
                new_word = ""
            elif len(word) in [1,2]:
                new_word += word
                new_title += new_word
                new_title += " "
                new_word = ""

        return new_title.strip()
