class Solution(object):
    def findFinalValue(self, nums, original):
        """
        :type nums: List[int]
        :type original: int
        :rtype: int
        """

        if original in nums:
            original = original * 2
            return self.findFinalValue(nums, original)
        else:
            return original
