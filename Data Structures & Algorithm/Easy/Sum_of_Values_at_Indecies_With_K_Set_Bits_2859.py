class Solution(object):
    def sumIndicesWithKSetBits(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """

        array = []
        counter = 0
        for i in range(0, len(nums), 1):
            for char in format(i, "03b"):
                if char == "1":
                    counter += 1

            if counter == k:
                array.append(nums[i])
                counter = 0
            else:
                counter = 0

        return sum(array)
