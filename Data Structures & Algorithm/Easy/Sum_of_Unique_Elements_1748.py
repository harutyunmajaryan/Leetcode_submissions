class Solution(object):
    def sumOfUnique(self, nums):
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
        
        sum_of_unique = 0
        for num in number_set:
            if number_set[num] == 1:
                sum_of_unique += num

        return sum_of_unique
