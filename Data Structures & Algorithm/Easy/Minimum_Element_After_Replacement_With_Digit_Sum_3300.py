class Solution(object):
    def minElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        array = []
        for num in nums:
            digit_sum = 0
            for char in str(num):
                digit_sum += int(char)
            array.append(digit_sum)

        return min(array)
