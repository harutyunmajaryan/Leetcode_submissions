class Solution(object):
    def intersection(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """

        output = []

        if len(nums1) >= len(nums2):
            for num in nums2:
                if num in nums1 and num not in output:
                    output.append(num)
        elif len(nums1) <= len(nums2):
            for num in nums1:
                if num in nums2 and num not in output:
                    output.append(num)
        
        return output
