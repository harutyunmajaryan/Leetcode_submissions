class Solution(object):
    def minimumOperations(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        number_of_operations = 0
        array = sorted(nums, reverse = False)
        for num in array:
            if num > 3:
                if num % 3 == 1 or num % 3 == 2:
                    number_of_operations += 1
            elif num < 3:
                number_of_operations += 1

        return number_of_operations
