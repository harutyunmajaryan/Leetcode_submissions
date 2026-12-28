class Solution(object):
    def canMakeArithmeticProgression(self, arr):
        """
        :type arr: List[int]
        :rtype: bool
        """

        sorted_arr = sorted(arr, reverse = False)
        diff = sorted_arr[0] - sorted_arr[1]


        status = False
        for i in range(0, len(sorted_arr), 1):
            if i + 1 <= len(sorted_arr) - 1:
                if sorted_arr[i] - sorted_arr[i + 1] == diff:
                    status = True
                    continue
                else:
                    status = False
                    break

        return status
