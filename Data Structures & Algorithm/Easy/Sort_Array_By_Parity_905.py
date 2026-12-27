class Solution(object):
    def sortArrayByParity(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """

        even_array = []
        odd_array  = []
        for num in nums:
            if num % 2 == 0:
                even_array.append(num)
            else:
                odd_array.append(num)

        even_array.extend(odd_array)
        return even_array
