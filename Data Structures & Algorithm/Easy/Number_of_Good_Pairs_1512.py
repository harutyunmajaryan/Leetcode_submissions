class Solution(object):
    def numIdenticalPairs(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """


        good_pairs = []
        for i in range(0, len(nums), 1):
            for j in range(i + 1, len(nums), 1):
                if nums[i] == nums[j]:
                    good_pairs.append((i, j))

        return len(good_pairs)
