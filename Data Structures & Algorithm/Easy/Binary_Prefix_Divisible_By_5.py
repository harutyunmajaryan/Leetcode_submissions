class Solution(object):
    def prefixesDivBy5(self, nums):
        """
        :type nums: List[int]
        :rtype: List[bool]
        """

        binary = ""
        array = []
        for num in nums:
            binary += str(num)
            if int(binary, 2) % 5 == 0:
                array.append(True)
            else:
                array.append(False)

        return array
