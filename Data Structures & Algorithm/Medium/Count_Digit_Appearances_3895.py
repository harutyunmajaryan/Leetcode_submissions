class Solution(object):
    def countDigitOccurrences(self, nums, digit):
        """
        :type nums: List[int]
        :type digit: int
        :rtype: int
        """

        counter = 0
        for num in nums:
            for dig in str(num):
                if int(dig) == digit:
                    counter += 1

        return counter
