class Solution(object):
    def transpose(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: List[List[int]]
        """
        total_array = []
        small_array = []
        index = 0
        for i in range(len(matrix[0])):
            for array in matrix:
                small_array.append(array[index])
            total_array.append(small_array)
            small_array = []
            index += 1

        return total_array
