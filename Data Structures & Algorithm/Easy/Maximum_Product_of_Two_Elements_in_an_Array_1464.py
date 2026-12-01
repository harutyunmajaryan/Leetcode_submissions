class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        first_max = max(nums)
        nums.remove(first_max)
        second_max = max(nums)

        return (first_max - 1) * (second_max - 1)
