class Solution(object):
    def countPartitions(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        
        """
        Increase the length of the first array and decrease the length fo the secodn array per iteration. Find the sum of these two array,
        then subtract second sum from the first sum and check if the difference is divisble by 2, meaning it is even. 
        If it is even, increase the counter by 1.
        return total counter
        """


        counter = 0 
        for i in range(0, len(nums) - 1, 1):
            sum1 = 0
            sum2 = 0
            for num1 in nums[0:(i+1)]:
                sum1 += num1
            for num2 in nums[(i+1):]:
                sum2 += num2

            if (sum1 - sum2) % 2 == 0:
                counter += 1

        return counter
