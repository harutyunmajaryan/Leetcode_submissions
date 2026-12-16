class Solution(object):
    def firstUniqueEven(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        number_map = {}
        for num in nums:
            if num not in number_map:
                number_map[num] = 1
            else:
                number_map[num] += 1
        
        status = False
        output = -1

        for num in nums:
            if num % 2 == 0 and number_map[num] == 1:
                status = True
                output = int(num)
                break
        
        if status:
            return output
        else:
            return -1
