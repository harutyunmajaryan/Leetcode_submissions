class Solution(object):
    def minimumIndex(self, capacity, itemSize):
        """
        :type capacity: List[int]
        :type itemSize: int
        :rtype: int
        """

        min_size = -1
        for num in sorted(capacity, reverse = False):
            if num >= itemSize:
                min_size = num
                break

        if min_size == -1:
            return -1
        else:
            for i in range(0, len(capacity), 1):
                if capacity[i] == min_size:
                    return i
