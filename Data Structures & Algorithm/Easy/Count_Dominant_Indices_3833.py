class Solution(object):
    def dominantIndices(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        count = 0
        for i in range(0, len(nums), 1):
            total = sum(nums[i+1:])
            length = len(nums[i+1:])
            if length >= 1:
                if nums[i] * length > total:
                    count += 1

        return count
