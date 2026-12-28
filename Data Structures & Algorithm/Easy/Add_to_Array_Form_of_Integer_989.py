class Solution(object):
    def addToArrayForm(self, nums, k):
        """
        :type num: List[int]
        :type k: int
        :rtype: List[int]
        """

        array_number = ""
        for num in nums:
            array_number += str(num)
        
        array = []
        result = str(int(array_number) + k)
        for char in result:
            array.append(int(char))

        return array
