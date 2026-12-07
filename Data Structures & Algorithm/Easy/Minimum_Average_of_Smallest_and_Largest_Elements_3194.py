class Solution(object):
    def minimumAverage(self, nums):
        """
        :type nums: List[int]
        :rtype: float
        """

        averages = []

        for i in range(len(nums) / 2 + 1):
            if nums:
               maxItem = float(max(nums))
               minItem = float(min(nums))
               averages.append(float((maxItem + minItem) / 2))
               nums.remove(maxItem); nums.remove(minItem)
            elif not nums:
                break

        return min(averages)
