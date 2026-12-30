class Solution(object):
    def maximumDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        best_diff = -1
        diff = -1
        for i in range(0, len(nums) - 1, 1):
            for j in range(i + 1, len(nums), 1):
                if nums[i] < nums[j]:
                    diff = nums[j] - nums[i]
                    if diff > best_diff:
                        best_diff = diff
                        diff = -1
                    else:
                        diff = -1
        
        return best_diff
