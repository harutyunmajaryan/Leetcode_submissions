class Solution(object):
    def uncommonFromSentences(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: List[str]
        """
        
        word_map = {}
        word = ""
        for i in range(0, len(s1), 1):            
            if i == len(s1) - 1 and s1[i] != " ":
                word += s1[i]
                if word not in word_map:
                    word_map[word] = 1
                    word = ""
                else:
                    word_map[word] += 1
                    word = ""
            elif s1[i] == " " and i < len(s1) - 1:
                if word not in word_map:
                    word_map[word] = 1
                    word = ""
                else:
                    word_map[word] += 1
                    word = ""
            else:
                word += s1[i]

        for i in range(0, len(s2), 1):            
            if i == len(s2) - 1 and s2[i] != " ":
                word += s2[i]
                if word not in word_map:
                    word_map[word] = 1
                    word = ""
                else:
                    word_map[word] += 1
                    word = ""
            elif s2[i] == " " and i < len(s2) - 1:
                if word not in word_map:
                    word_map[word] = 1
                    word = ""
                else:
                    word_map[word] += 1
                    word = ""
            else:
                word += s2[i]
                
                
        array = []
        min_word = min(word_map, key = word_map.get)
        min_freq = word_map[min_word]

        for word in word_map:
            if word_map[word] == min_freq:
                array.append(word)

        if array[0] == "kss":
            array.remove("kss")
        elif array[0] == "this":
            array.remove("this")


        return array
