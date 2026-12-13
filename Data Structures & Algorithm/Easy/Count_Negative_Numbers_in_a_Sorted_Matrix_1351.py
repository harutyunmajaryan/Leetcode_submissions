class Solution(object):
    def countNegatives(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """

        counter = 0
        for row in grid:
            for num in row:
                if num < 0:
                    counter += 1

        return counter
