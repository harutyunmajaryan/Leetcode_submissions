class Solution(object):
    def mapWordWeights(self, words, weights):
        """
        :type words: List[str]
        :type weights: List[int]
        :rtype: str
        """

        char_map = {}
        for i in range(0, 26, 1):
            char_map[chr(97 + i)] = weights[i]
        
        order_map = {}
        for i in range(0,26,1):
            order_map[i] = chr(122 - i)
        
        print(order_map)
        word_to_number = []
        for word in words:
            total = 0
            for char in word:
                total += char_map[char]
            word_to_number.append(total % 26)
        
        string = ""
        for num in word_to_number:
            string += str(order_map[num])

        return string
