class Solution(object):
    def limitOccurrences(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """


        number_set = {}

        for num in nums:
            if num not in number_set:
                number_set[num] = 1
            else:
                number_set[num] += 1
        
        seen = []
        for num in nums:
            if number_set[num] > k and num not in seen:
                for _ in range(k):
                    seen.append(num)
            elif number_set[num] <= k and num not in seen:
                for _ in range(number_set[num]):
                    seen.append(num)
        
        return seen
