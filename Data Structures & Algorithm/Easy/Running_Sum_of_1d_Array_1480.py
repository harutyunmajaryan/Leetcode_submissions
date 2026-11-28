class Solution(object):
    def runningSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """

        new_array = []
        i = 0
        total_sum = 0
        for j in range(i, len(nums), 1):
                total_sum += nums[j]
                i += 1
                new_array.append(total_sum)

        return new_array
