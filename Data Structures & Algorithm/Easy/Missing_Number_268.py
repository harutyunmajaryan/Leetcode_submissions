class Solution(object):
    def missingNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        """
        We go through each number from 1 to len(nums), including the max number.
        We check if i is not in the array then we return that number, otherwise we pass and return len(nums) + 1
        """
 
        number = -1
        for i in range(0, len(nums) + 1, 1):
            if i in nums:
                pass
            else:
                number = i
                break
        
        if number == -1:
            return max(nums) + 1
        else:
            return number
