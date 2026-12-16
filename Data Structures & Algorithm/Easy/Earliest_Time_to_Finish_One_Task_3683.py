class Solution(object):
    def earliestTime(self, tasks):
        """
        :type tasks: List[List[int]]
        :rtype: int
        """

        array = []
        for task in tasks:
            total_duration = task[0] + task[1]
            array.append(total_duration)

        return min(array)
