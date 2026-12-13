class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        max_occurance = 0
        occurance = 0

        for num in nums:
            if num == 1:
                occurance += 1
                if occurance > max_occurance:
                    max_occurance = occurance
            else:
                occurance = 0

        return max_occurance
