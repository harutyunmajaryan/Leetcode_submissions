class Solution(object):
    def countDominantElements(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        dominant = 0

        if len(nums) == 1:
            return 1
        else:
            if nums[0] >= nums[1]:
                dominant += 1
            if nums[len(nums) - 1] >= nums[len(nums) - 2]:
                dominant += 1
        
        for i in range(1, len(nums) - 1, 1):
            if 2 * nums[i] >= nums[i-1] + nums[i+1]:
                dominant += 1
        
        return dominant
