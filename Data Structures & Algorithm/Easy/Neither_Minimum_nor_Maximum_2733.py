class Solution(object):
    def findNonMinOrMax(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        if len(nums) == 1 or len(nums) == 0:
            return -1
        else:
            nums.remove(max(nums))
            nums.remove(min(nums))

        if not nums:
            return -1
        else:
            return nums[0]
