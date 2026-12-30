class Solution(object):
    def maximumValue(self, strs):
        """
        :type strs: List[str]
        :rtype: int
        """

        number_array = []

        for word in strs:
            if word.isdigit():
                number_array.append(int(word))
            else:
                number_array.append(len(word))

        return max(number_array)
