class Solution(object):
    def findLucky(self, arr):
        """
        :type arr: List[int]
        :rtype: int
        """
        number_map = {}

        for num in arr:
            if num not in number_map:
                number_map[num] = 1
            else:
                number_map[num] += 1
        
        max_val = 0
        for num in number_map:
            if number_map[num] == int(num):
                if number_map[num] > max_val:
                    max_val = number_map[num]
        
        if max_val == 0:
            return -1
        else:
            return max_val
