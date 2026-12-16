class Solution(object):
    def kLengthApart(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: bool
        """

        array = []
        for index, binary in enumerate(nums, start = 0):
            if binary == 1:
                array.append((binary, index))
        
        if len(array) in [0,1]:
            return True

        status = False
        for i in range(0, len(array), 1):
            if i + 1 <= len(array) - 1:
                if array[i+1][1] - array[i][1] > k:
                    status = True
                else:
                    status = False
                    break

        return status
