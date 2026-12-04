class Solution(object):
    def alternatingSum(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        total_sum = nums[0]
        for i in range(1, len(nums), 1):
            if i % 2 == 1:
                total_sum -= nums[i]
            else:
                total_sum += nums[i]

        return total_sum
