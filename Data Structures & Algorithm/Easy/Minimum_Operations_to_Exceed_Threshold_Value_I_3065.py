class Solution(object):
    def minOperations(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """

        nums = sorted(nums, reverse = False)
        counter = 0
        for num in nums:
            if num >= k:
                break
            else:
                counter += 1

        return counter
