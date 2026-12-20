class Solution(object):
    def findDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """

        number_map = {}
        for num in nums:
            if num not in number_map:
                number_map[num] = 1
            else:
                number_map[num] += 1

        duplicate_array = []
        for num in number_map:
            if number_map[num] > 1:
                duplicate_array.append(num)

        return duplicate_array
