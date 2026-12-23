class Solution(object):
    def isMiddleElementUnique(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """

        number_set = {}
        for num in nums:
            if num not in number_set:
                number_set[num] = 1
            else:
                number_set[num] += 1
        
        middle_index = len(nums) / 2
        if number_set[nums[middle_index]] == 1:
            return True
        else:
            return False
