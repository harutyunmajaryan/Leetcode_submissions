class Solution(object):
    def averageValue(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        length = 0
        total = 0
        for num in nums:
            if num % 2 == 0 and num % 3 == 0:
                total += num
                length += 1

        if length == 0:
            return 0
        else:
            return total / length
