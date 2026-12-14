class Solution(object):
    def dominantIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        """
        Firstly, we take the maximum number and set status to False, then we loop through the numbers, if we reache the maximum we just pass, otherwise if the num * 2 <= max_number which
        shows that the max_number is twice as big as the number we set the status to True. But whenever we find a number that is not as twice less as the maximum we set the status to False
        and then break the loop.
        Finally, we check if the status is True we return the index of maximum number, otherwise return -1.
        """
        
        max_number = max(nums)
        status = False

        for num in nums:
            if num == max_number:
                pass
            elif num * 2 <= max_number:
                status = True
            elif num * 2 > max_number:
                status = False
                break

        if status:
            for index, num in enumerate(nums, start = 0):
                if num == max_number:
                    return index
        else:
            return -1
