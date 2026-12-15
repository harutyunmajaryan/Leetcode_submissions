class Solution(object):
    def numberOfSpecialChars(self, word):
        """
        :type word: str
        :rtype: int
        """
        """
         So what we need to do is to iterate index from 97 to 123 which will take 97,98,99...until 122
         These are the ASCII numbers that chr(i) converts into lowercase english letters
         We check, if both lowercase and uppercase appear in word and do not appear in seen array then
         Incremenet counter by 1, otherwise if the uppercase and lowercase indeed appear in the word
         But does appears in seen array meaning that we already saw this char we dont need to increase the counter
         therefore we just need to pass and basically ignore it.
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
