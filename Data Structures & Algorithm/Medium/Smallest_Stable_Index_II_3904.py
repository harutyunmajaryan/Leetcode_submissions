class Solution(object):
    def firstStableIndex(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """

	"""
	THIS IS NOT COMPLETE DUE TO ITS RUN TIME.
	The algorithm works perfectly, however for large inputs, it throws time limit exceeded error
	"""

        first_half = None
        second_half = None

        index = 0
        for i in range(1, len(nums) + 1, 1):
            first_half = nums[0:i]
            second_half = nums[(i - 1):]
            max_val = max(first_half)
            min_val = min(second_half)     
            if max_val - min_val <= k:
                return i - 1

        return -1
