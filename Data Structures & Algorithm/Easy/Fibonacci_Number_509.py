class Solution(object):
    def fib(self, n):
        """
        :type n: int
        :rtype: int
        """

        array = [0,1]

        if n == 0:
            return 0
        
        index = 0
        for _ in range(n - 2):
            a = array[index]    # a = 0
            b = array[index + 1]    # b = 1
            c = a + b       # c = a + b = 1
            array.append(c) # array = [0,1,1]
            a = b           # a = 1
            b = c           # b = 1
            index += 1      #index = 1

        return array[n-1] + array[n - 2]
