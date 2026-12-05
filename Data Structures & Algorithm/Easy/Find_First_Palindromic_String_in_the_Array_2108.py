class Solution(object):
    def firstPalindrome(self, words):
        """
        :type words: List[str]
        :rtype: str
        """
        
        output = ""
        for word in words:
            if word == word[::-1]:
                output += word
                break

        return output
