class Solution(object):
    def smallestNumber(self, n, t):
        """
        :type n: int
        :type t: int
        :rtype: int
        """
        
        for _ in range(10):
            print(n)
            product = 1
            for num in str(n):
                product *= int(num)
            if product % t == 0:
                break
            else:
                n += 1

        return n
