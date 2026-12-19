class Solution(object):
    def missingNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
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
