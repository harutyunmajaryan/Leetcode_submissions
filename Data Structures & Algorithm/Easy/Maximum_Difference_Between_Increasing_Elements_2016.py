class Solution(object):
    def maximumDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        """
        Use brute-force technique to iterate numbers from i to the end, by shifting positions by 1 to the right for each iteration.
        Check if there is an increasing order, find the difference and comapre with best_diff.
        If it is bigger than best difference then make it the new biggest difference.
        Return the highest difference.
        """

        best_diff = -1
        diff = -1
        for i in range(0, len(nums) - 1, 1):     #Brute-force
            for j in range(i + 1, len(nums), 1):
                if nums[i] < nums[j]:
                    diff = nums[j] - nums[i]
                    if diff > best_diff:
                        best_diff = diff
                        diff = -1
                    else:
                        diff = -1
        
        return best_diff
