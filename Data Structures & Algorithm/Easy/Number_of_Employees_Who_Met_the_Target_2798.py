class Solution(object):
    def numberOfEmployeesWhoMetTarget(self, hours, target):
        """
        :type hours: List[int]
        :type target: int
        :rtype: int
        """

        counter = 0
        for num in hours:
            if num >= target:
                counter += 1

        return counter
