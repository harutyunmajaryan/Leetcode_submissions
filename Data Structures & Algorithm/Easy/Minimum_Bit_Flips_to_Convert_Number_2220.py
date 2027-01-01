class Solution(object):
    def minBitFlips(self, start, goal):
        """
        :type start: int
        :type goal: int
        :rtype: int
        """

        binary_start = format(start, "b")
        binary_goal = format(goal, "b")

        max_length = max([len(binary_start), len(binary_goal)])

        while len(binary_start) != max_length:
            binary_start = "0" + binary_start
        
        while len(binary_goal) != max_length:
            binary_goal = "0" + binary_goal
        
        
        steps = 0
        for char1, char2 in zip(binary_start, binary_goal):
            if char1 == char2:
                pass
            else:
                steps += 1

        return steps
