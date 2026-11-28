class Solution(object):
    def smallerNumbersThanCurrent(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """

        count_list = []

        for num1 in nums:
            count = 0
            for num2 in nums:
                if num1 > num2:
                    count += 1
            count_list.append(count)

        return count_list            

        
