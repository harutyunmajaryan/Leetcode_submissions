class Solution(object):
    def firstStableIndex(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """

        for i in range(0, len(nums), 1):
            max_val = max(nums[0:(i+1)])
            min_val = min(nums[i:len(nums)])
            score = max_val - min_val
            if score <= k:
                return i

        return -1
