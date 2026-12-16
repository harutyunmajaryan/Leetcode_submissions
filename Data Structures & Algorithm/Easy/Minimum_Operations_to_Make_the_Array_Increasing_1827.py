class Solution(object):
    def minOperations(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        new_array = [nums[0]]

        counter = 0
        for i in range(1, len(nums), 1):
            if i <= len(nums) - 1:
                if nums[i] > new_array[i-1]:
                    new_array.append(nums[i])
                    continue
                elif nums[i] == new_array[i-1]:
                    counter += 1
                    new_array.append(nums[i] + 1)
                elif nums[i] < new_array[i - 1]:
                    counter += new_array[i-1] - nums[i] + 1
                    new_array.append(new_array[i-1] + 1)
        
        return counter
