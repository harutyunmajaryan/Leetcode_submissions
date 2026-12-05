class Solution(object):
    def prefixCount(self, words, pref):
        """
        :type words: List[str]
        :type pref: str
        :rtype: int
        """
        
        counter = 0
        for word in words:
            if word[0:len(pref)] == pref:
                counter += 1

        return counter
