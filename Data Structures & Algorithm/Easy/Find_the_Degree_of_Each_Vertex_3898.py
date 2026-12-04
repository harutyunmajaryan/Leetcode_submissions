class Solution(object):
    def findDegrees(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: List[int]
        """

        if len(matrix) == 1 or len(matrix) == 0:
            return matrix[0]

        final_array = []
        for j in range(len(matrix[0])):
            final_array.append(0)

        for array in matrix:
            for i in range(0, len(array), 1):
                final_array[i] += array[i]

        return final_array
