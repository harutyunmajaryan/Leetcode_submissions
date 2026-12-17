class Solution(object):
    def countPrefixes(self, words, s):
        """
        :type words: List[str]
        :type s: str
        :rtype: int
        """

        word_map = {}
        for word in words:
            if word not in word_map:
                word_map[word] = 1
            else:
                word_map[word] += 1

        counter = 0
        for i in range(0, len(s), 1):
            if s[0:i+1] in words:
                counter += word_map[s[0:i+1]]

        return counter
