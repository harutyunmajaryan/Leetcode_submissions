class Solution(object):
    def smallestEqual(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        index_array = []
        for i in range(0, len(nums), 1):
            if i % 10 == nums[i]:
                index_array.append(i)
            else:
                pass    

        if not index_array:
            return -1
        else:
            return min(index_array)
