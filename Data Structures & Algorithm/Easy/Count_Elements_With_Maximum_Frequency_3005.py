class Solution(object):
    def maxFrequencyElements(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        freq_map = {}
        for num in nums:
            if num not in freq_map:
                freq_map[num] = 1
            else:
                freq_map[num] += 1

        max_freq = max(freq_map.values())
        total = 0

        for num in freq_map.values():
            if num == max_freq:
                total += num

        return total
