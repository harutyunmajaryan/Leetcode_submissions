class Solution(object):
    def findOcurrences(self, text, first, second):
        """
        :type text: str
        :type first: str
        :type second: str
        :rtype: List[str]
        """

        array = []
        for word in text.split():
            array.append(word)

        output = []
        for i in range(0, len(array), 1):
            if i + 2 <= len(array) - 1:
                if array[i] == first and array[i+1] == second:
                    output.append(array[i+2])

        return output
