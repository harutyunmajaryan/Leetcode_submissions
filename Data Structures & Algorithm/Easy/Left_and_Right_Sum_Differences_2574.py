class Solution(object):
    def leftRightDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """

        rightArray = [0]
        leftArray = [0]

        sumRight= 0
        sumLeft = 0
        for num in nums[0:len(nums) - 1]:
            sumLeft += num
            leftArray.append(sumLeft)

        for num in nums[::-1][0:len(nums) - 1]:
            sumRight += num
            rightArray.append(sumRight)

        final_array = []
        for num1, num2 in zip(leftArray, rightArray[::-1]):
            final_array.append(abs(num1 - num2))

        return final_array
