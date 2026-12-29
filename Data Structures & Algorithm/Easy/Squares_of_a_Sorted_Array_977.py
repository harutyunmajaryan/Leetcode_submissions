class Solution(object):
    def sortedSquares(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        
        """
        You need to return an array of squared number, in ascending order.
        So you create a new empty array,then loop through all the numbers in nums, square them and add to the new empty array.
        Return sorted array, in asecnding order: from smallest to largest.
        """

        squared_nums = []
        for num in nums:
            squared_nums.append(pow(num, 2))

        return sorted(squared_nums, reverse = False)
