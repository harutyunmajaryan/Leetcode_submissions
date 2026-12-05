class Solution(object):
    def checkIfPangram(self, sentence):
        """
        :type sentence: str
        :rtype: bool
        """
        ASCII_map = {}
        sentence = sentence.lower()
        for i in range(97, 123, 1):
            if i not in ASCII_map:
                ASCII_map[i] = 0
            else:
                ASCII_map[i] += 0

        
        for char in sentence:
            if ord(char) in ASCII_map:
                ASCII_map[ord(char)] += 1
            else:
                pass
        
        status = False
        for val in ASCII_map.values():
            if val == 0:
                status = False
                break
            elif val >= 1:
                status = True

        return status
