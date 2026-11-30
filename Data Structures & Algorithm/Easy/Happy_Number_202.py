class Solution(object):
    def isHappy(self, n):
        """
        :type n: int
        :rtype: bool
        """

        array = []
        if (0 <= n <= 9) and n != 1 and n != 7:
            return False
        elif n == 1 or n == 7:
            return True

        output = 0
        if n >= 10:
            for char in str(n):
                array.append(char)
            for num in array[:]:
                output += pow(int(num), 2)

            if output == 1:
                return True
            else:
                n = output
                return self.isHappy(n)  
