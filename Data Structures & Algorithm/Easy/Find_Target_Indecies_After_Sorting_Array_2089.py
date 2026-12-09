class Solution(object):
    def targetIndices(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """

        nums = sorted(nums, reverse = False)
        target_array = []

        for index, num in enumerate(nums, start = 0):
            if num == target:
                target_array.append(index)

        return target_array
