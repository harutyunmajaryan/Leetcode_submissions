class Solution(object):
    def kthFactor(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: int
        """
        
        array = []
        for i in range(1, n + 1, 1):
            if n % i == 0:
                array.append(i)

        if len(array) < k:
            return -1
        else:
            return array[k-1]
