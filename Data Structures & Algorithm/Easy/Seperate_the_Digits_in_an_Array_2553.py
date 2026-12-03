class Solution(object):
    def separateDigits(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        array = []
        new_list = []
        for num in nums:
            array.append(str(num))

        for num in array:
            if len(num) == 1:
                new_list.append(int(num))
            elif len(num) > 1:
                for i in range(0, len(num), 1):
                    new_list.append(int(num[i]))

        return new_list
