class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        number_set = {}
        n = len(nums)

        for num in nums:
            if num not in number_set:
                number_set[num] = 1
            else:
                number_set[num] += 1

        max_occurance = max(number_set.values())
        max_val = max(number_set, key=number_set.get)
        if max_occurance > n / 2:
            return max_val
