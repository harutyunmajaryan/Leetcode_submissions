class Solution(object):
    def maximizeExpressionOfThree(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        """
        In order to maximize the score of 3 distinct values, it is important to pick 2 maxmimum values and add them, then subtract the minimum from the sum. 
        This preserves the constraint of (a + b - c).
        """

        max1 = max(nums)
        nums.remove(max1)
        max2 = max(nums)
        min1 = min(nums)


        return max1 + max2 - min1
