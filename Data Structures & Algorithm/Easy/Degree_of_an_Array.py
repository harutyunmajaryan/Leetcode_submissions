class Solution(object):
    def findShortestSubArray(self, nums):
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
    
        max_num = max(number_map, key = number_map.get)
        max_freq = number_map[max_num]
        array = []
        for num in number_map:
            if number_map[num] == max_freq:
                array.append(num)
        
        ans = len(nums)
        for target in array:
            first = nums.index(target)
            last = len(nums) - 1 - nums[::-1].index(target)
            ans = min(ans, last - first + 1)
        
        return ans
