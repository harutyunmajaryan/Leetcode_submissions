class Solution(object):
    def restoreString(self, s, indices):
        """
        :type s: str
        :type indices: List[int]
        :rtype: str
        """

        array = []
        for char, index in zip(s, indices):
            array.append((char, index))
        
        array = sorted(array, key = lambda pair: pair[1], reverse = False)
        string = ""    
        for pair in array:
            string += pair[0]

        return string
