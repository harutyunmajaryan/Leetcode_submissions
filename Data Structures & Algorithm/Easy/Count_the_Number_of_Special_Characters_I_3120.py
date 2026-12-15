class Solution(object):
    def numberOfSpecialChars(self, word):
        """
        :type word: str
        :rtype: int
        """
    
        counter = 0
        seen = []

        for i in range(97, 123, 1):
            if chr(i).lower() in word and chr(i).upper() in word and (chr(i).lower() in seen or chr(i).upper() in seen):
                pass
            elif chr(i).lower() in word and chr(i).upper() in word and (chr(i).lower() not in seen and chr(i).upper() not in seen):
                seen.append(chr(i).lower())
                seen.append(chr(i).upper())
                counter += 1

        return counter
