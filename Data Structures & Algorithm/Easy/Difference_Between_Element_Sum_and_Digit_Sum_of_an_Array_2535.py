class Solution(object):
    def differenceOfSum(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        element_sum = sum(nums)
        digit_sum = 0

        for num in nums:
            for char in str(num):
                digit_sum += int(char)

        return abs(element_sum - digit_sum)
