class Solution(object):
    def smallestIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        index = -1
        

        for i, num in enumerate(nums):
            digit_sum = 0
            for digit in str(num):
                digit_sum += int(digit)

            if digit_sum == i:
                index = i
                break
            else:
                continue

        return index
