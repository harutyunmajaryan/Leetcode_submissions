class Solution(object):
    def getSneakyNumbers(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """

        number_set = {}
        for num in nums:
            if num not in number_set:
                number_set[num] = 1
            else:


        duplicate_array = []
        for num in number_set:
            if number_set[num] > 1:
                duplicate_array.append(num)

        return duplicate_array
