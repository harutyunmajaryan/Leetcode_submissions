class Solution(object):
    def repeatedNTimes(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        number_set = {}
        for num in nums:
            if num not in number_set:
                number_set[num] = 1
            else:
                number_set[num] += 1

        desired_val = None
        for key in number_set:
            if number_set[key] > 1:
                desired_val = int(key)
                break

        return desired_val
