class Solution(object):
    def sortEvenOdd(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """

        if len(nums) <= 2:
            return nums
        
        even_array = []
        odd_array = []

        for i in range(len(nums)):
            if i % 2 == 0:
                even_array.append(nums[i])
            else:
                odd_array.append(nums[i])
        
        even_array = sorted(even_array, reverse = False)
        odd_array = sorted(odd_array, reverse = True)
        
        output = []
        if len(even_array) > len(odd_array):
            for i in range(len(odd_array)):
                output.append(even_array[i])
                output.append(odd_array[i])

            output.extend(even_array[len(odd_array):])
            ###
        elif len(even_array) < len(odd_array):
            for i in range(len(even_array)):
                output.append(even_array[i])
                output.append(odd_array[i])

            output.extend(odd_array[len(even_array):])
        else:
            for num1, num2 in zip(even_array, odd_array):
