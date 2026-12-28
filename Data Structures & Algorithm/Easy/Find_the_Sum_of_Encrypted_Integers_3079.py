class Solution(object):
    def sumOfEncryptedInt(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        new_array = []
        for num in nums:
            max_digit = max(str(num))
            length = len(str(num))
            new_array.append(int(length * max_digit))
        
        return sum(new_array)
