class Solution(object):
    def countDistinctIntegers(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        seen = set()
        for num in nums:
            new_int = int(str(num)[::-1])
            seen.add(num)
            seen.add(new_int)
        
        return len(seen)
