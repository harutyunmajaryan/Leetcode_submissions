class Solution(object):
    def dominantIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        max_number = max(nums)
        status = False

        for num in nums:
            if num == max_number:
                pass
            elif num * 2 <= max_number:
                status = True
            elif num * 2 > max_number:
                status = False
                break

        if status:
            for index, num in enumerate(nums, start = 0):
                if num == max_number:
                    return index
        else:
            return -1
