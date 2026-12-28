class Solution(object):
    def missingMultiple(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """

        for i in range(k, (len(nums) + 2) * k, k):
            if i not in nums:
                return i
