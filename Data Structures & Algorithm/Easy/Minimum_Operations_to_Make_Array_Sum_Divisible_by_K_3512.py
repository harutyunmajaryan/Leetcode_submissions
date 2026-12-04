class Solution(object):
    def minOperations(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """

        total = 0
        for num in nums:
            total += num

        if total % k == 0:
            return 0
        else:
            return total % k

