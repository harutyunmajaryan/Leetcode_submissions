class Solution(object):
    def sumDivisibleByK(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """

        number_map = {}
        for num in nums:
            if num not in number_map:
                number_map[num] = 1
            else:
                number_map[num] += 1

        total = 0
        for num in number_map:
            if number_map[num] % k == 0:
                total += num * number_map[num]

        return total
