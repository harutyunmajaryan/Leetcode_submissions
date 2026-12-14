class Solution(object):
    def threeConsecutiveOdds(self, arr):
        """
        :type arr: List[int]
        :rtype: bool
        """
        status = False
        for i in range(0, len(arr), 1):
            if i + 2 <= len(arr) - 1:
                if arr[i] % 2 == 1 and arr[i + 1] % 2 == 1 and arr[i + 2] % 2 == 1:
                    status = True
                    break

        return status
