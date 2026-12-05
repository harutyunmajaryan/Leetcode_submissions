class Solution(object):
    def sumOfSquares(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        n = len(nums)
        total = 0

        for i in range(0, len(nums), 1):
            if n % (i + 1) == 0:
                total += pow(nums[i], 2)

        return total
