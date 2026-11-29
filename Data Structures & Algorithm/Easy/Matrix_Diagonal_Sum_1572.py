class Solution(object):
    def diagonalSum(self, mat):
        """
        :type mat: List[List[int]]
        :rtype: int
        """
        
        total_sum = 0
        for i in range(0, len(mat), 1):
            for j in range(0, len(mat[0]), 1):
                if i == j or i + j == len(mat) - 1:
                    total_sum += mat[i][j]

        return total_sum
