class Solution(object):
    def findMaxK(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        if not nums:
            return -1
        
        output = -1
        max_val = max(nums)
        if max_val <= 0:
            return -1

        for num in nums:
            if num == -max_val:
                output = max_val
                break
        else:
                while max_val in nums:
                    nums.remove(max_val)
                output = self.findMaxK(nums)
        
        return output



 
