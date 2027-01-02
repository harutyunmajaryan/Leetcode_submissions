class Solution(object):
    def countDistinctIntegers(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        """
        We need to add reversed numbers to the set as well and count the total number of DISTINCT values.
        Imagine if we have number 13 and 31 in nums, if we flip those, they will become 31 and 13 which already exist in the array, therefore they are not considered distinct/
        Return the total number of distinct numbers
        """

        seen = set()
        for num in nums:
            new_int = int(str(num)[::-1])
            seen.add(num)
            seen.add(new_int)
        
        return len(seen)
