class Solution(object):
    def checkStraightLine(self, coordinates):
        """
        :type coordinates: List[List[int]]
        :rtype: bool
        """
        x1 = coordinates[0][0]
        y1 = coordinates[0][1]
        x2 = coordinates[1][0]
        y2 = coordinates[1][1]

        dx = x2 - x1
        dy = y2 - y1
        status = True

        for i in range(2, len(coordinates), 1):
            x, y = coordinates[i]
            if dy * (x - x1) != dx * (y - y1):
                status = False
                break

        return status
