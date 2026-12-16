class Solution(object):
    def findKthPositive(self, arr, k):
        """
        :type arr: List[int]
        :type k: int
        :rtype: int
        """

        missing_numbers = []
        for i in range(1, max(arr), 1):
            if i not in arr:
                missing_numbers.append(i)
        
        if k <= len(missing_numbers):
            return missing_numbers[k - 1]
        else:
            return arr[-1] + (k - len(missing_numbers))
