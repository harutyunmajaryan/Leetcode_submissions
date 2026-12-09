class Solution(object):
    def addedInteger(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: int
        """

        nums1 = sorted(nums1, reverse = False)
        nums2 = sorted(nums2, reverse = False)

        if not nums1:
            return []
        if not nums2:
            return []

        diff = 0

        for num1, num2 in zip(nums1, nums2):
            diff = num2 - num1
            break

        return diff
