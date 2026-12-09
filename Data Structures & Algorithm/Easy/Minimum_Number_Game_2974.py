class Solution(object):
    def numberGame(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """

        if not nums:
            return None

        min_val1 = 0
        min_val2 = 0

        new_array = []

        for _ in range(0, len(nums) / 2, 1):
            min_val1 = min(nums)
            nums.remove(min_val1)
            min_val2 = min(nums)
            nums.remove(min_val2)

            new_array.append(min_val2)
            new_array.append(min_val1)

        return new_array
