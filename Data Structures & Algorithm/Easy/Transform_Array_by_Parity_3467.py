class Solution(object):
    def transformArray(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """

        for num in nums[:]:
            if num % 2 == 0:
                nums.remove(num)
                nums.append(0)
            else:
                nums.remove(num)
                nums.append(1)
        
        return sorted(nums, reverse = False)
