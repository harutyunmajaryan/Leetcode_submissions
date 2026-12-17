class Solution(object):
    def countWords(self, words1, words2):
        """
        :type words1: List[str]
        :type words2: List[str]
        :rtype: int
        """

        word_map1 = {}
        word_map2 = {}

        for word in words1:
            if word not in word_map1:
                word_map1[word] = 1
            else:
                word_map1[word] += 1

        for word in words2:
            if word not in word_map2:
                word_map2[word] = 1
            else:
                word_map2[word] += 1

        new_array = []
        for word in words1:
            new_array.append(word)
        
        counter = 0
        for num in new_array:
            if num in word_map1 and num in word_map2:
                if word_map1[num] == 1 and  word_map2[num] == 1:
                    counter += 1
                else:
                    pass
            else:
                pass
        return counter
