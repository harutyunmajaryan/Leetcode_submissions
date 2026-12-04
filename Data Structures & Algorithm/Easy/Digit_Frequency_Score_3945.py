class Solution(object):
    def digitFrequencyScore(self, n):
        """
        :type n: int
        :rtype: int
        """
        total = 0
        number_map = {}
        n = str(n)

        for num in n:
            if num not in number_map:
                number_map[num] = 1
            else:
                number_map[num] += 1

        for num in number_map:
            total += int(num) * number_map[num]

        return total

