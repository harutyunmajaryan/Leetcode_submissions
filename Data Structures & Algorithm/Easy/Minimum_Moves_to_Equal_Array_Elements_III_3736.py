class Solution(object):
    def minMoves(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        max_number = max(nums)
        total = 0
        for num in nums:
            total += abs(num - max_number)

        return total
