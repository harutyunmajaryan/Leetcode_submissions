class Solution(object):
    def kLengthApart(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: bool
        """

        """
        So we iterate index and number inside the array called nums, and we take the tuple of the number and index together if and only if the number is 1 and not 0. 
        Thus, we will end up having an array called array in which are stored those tupils. Then we iterate again and check if the difference of indevies at i and i + 1 are at least 2,
        which means if the difference is >= 2 then set hte status to True, otherwise set to False and braek immidietly.
        return status at the end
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
