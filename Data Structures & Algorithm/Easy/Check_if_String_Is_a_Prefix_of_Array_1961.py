class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """


        status = False
        new_string = ""
        for word in words:
            new_string += word
            if new_string == s:
                status = True
                break


        return status
