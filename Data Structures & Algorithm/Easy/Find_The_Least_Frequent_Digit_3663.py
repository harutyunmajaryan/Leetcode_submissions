class Solution(object):
    def getLeastFrequentDigit(self, n):
        """
        :type n: int
        :rtype: int
        """

        number_map = {}
        for num in str(n):
            if num not in number_map:
                number_map[num] = 1
            else:
                number_map[num] += 1

        min_val = min(number_map.values())
        array = []

        for num in number_map:
            if number_map[num] == min_val:
                array.append(int(num))

        return min(array)
