class Solution(object):
    def uniqueOccurrences(self, arr):
        """
        :type arr: List[int]
        :rtype: bool
        """

        number_map = {}
        for num in arr:
            if num not in number_map:
                number_map[num] = 1
            else:
                number_map[num] += 1
        

        frequencies = []
        status = False
        for freq in number_map.values():
            if freq not in frequencies:
                frequencies.append(freq)
                status = True
            else:
                status = False
                break
        
        return status
