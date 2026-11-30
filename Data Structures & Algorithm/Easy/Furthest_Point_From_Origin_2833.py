class Solution(object):
    def furthestDistanceFromOrigin(self, moves):
        """
        :type moves: str
        :rtype: int
        """

        origin = 0

        for i in range(0, len(moves), 1):
            if i <= len(moves) - 1:
                if moves[i] == "L":
                    origin -= 1
                elif moves[i] == "R":
                    origin += 1
                else:
                    pass

        for i in range(0, len(moves), 1):
            if i <= len(moves) - 1:
                if moves[i] == "_" and origin >= 0:
                    origin += 1
                elif moves[i] == "_" and origin <= 0:
                    origin -= 1
                else:
                    pass

        return abs(origin)
