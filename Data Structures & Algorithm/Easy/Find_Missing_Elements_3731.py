class Solution(object):
    def findMissingElements(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """

        missing_items = []
        nums = sorted(nums, reverse = False)

        for i in range(0, len(nums), 1):
            if i <= len(nums) - 2:
                diff = nums[i + 1] - nums[i]
                if diff == 1:
                    pass
                else:
                    for j in range(nums[i], nums[i] + diff - 1, 1):
                        missing_items.append(j + 1)

        return missing_items
