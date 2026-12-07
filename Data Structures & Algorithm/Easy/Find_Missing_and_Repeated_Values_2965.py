class Solution(object):
    def findMissingAndRepeatedValues(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: List[int]
        """

        number_map = {}
        output = []
        n = len(grid[0]) ** 2

        for array in grid:
            for num in array:
                if num not in number_map:
                    number_map[num] = 1
                else:
                    number_map[num] += 1
        
        for num in number_map:
            if number_map[num] > 1:
                output.append(num)
        
        min_val = min(number_map)
        max_val = max(number_map)
        
        if n not in number_map:
            for i in range(1, max_val + 2, 1):
                if i not in number_map:
                    output.append(i)
        else:
            for i in range(1, max_val + 1, 1):
                if i not in number_map:
                    output.append(i)

        return output
