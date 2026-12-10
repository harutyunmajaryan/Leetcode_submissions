class Solution(object):
    def findGCD(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        """
        find the common divisior of maximum and minimum, so first we check if max is divisible by min, if no then we need to find the the minimum divisor of both
        """

        min_val = min(nums)
        max_val = max(nums)

        if max_val % min_val == 0:
            return min_val
        else:
            num = min_val
            while max_val % min_val != 0 or num % min_val != 0:
                min_val -=1

            return min_val
