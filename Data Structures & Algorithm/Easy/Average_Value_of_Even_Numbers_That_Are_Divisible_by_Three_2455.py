class Solution(object):
    def averageValue(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        """
        We need to loop all numbers in the array, called nums, then check whether the number is even and divisible by 3,
        So if number % 2 == 0 and number % 3 == 0, we add to total adn increase the length. 
        Finally, we return the average value by dividing total by length.
        """

        length = 0
        total = 0
        for num in nums:
            if num % 2 == 0 and num % 3 == 0:
                total += num
                length += 1

        if length == 0:
            return 0
        else:
            return total / length
