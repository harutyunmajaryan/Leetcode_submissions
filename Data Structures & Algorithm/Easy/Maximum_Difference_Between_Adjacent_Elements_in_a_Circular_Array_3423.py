class Solution(object):
    def maxAdjacentDistance(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        max_diff = abs(nums[0] - nums[len(nums) - 1])

        for i in range(0, len(nums), 1):
            if i + 1 <= len(nums) - 1:
                if abs(nums[i] - nums[i+1]) > max_diff:
                    max_diff = abs(nums[i] - nums[i+1])

        return max_diff
