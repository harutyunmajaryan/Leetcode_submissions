class Solution(object):
    def countEven(self, num):
        """
        :type num: int
        :rtype: int
        """
        """
          So we loop inside hte values from 2 to num, including num thats why I wrote num + 1 in the range.
          we take the string of that number and add its digit sum to total and chekc if the total is even then incremenet the counter
          otherwise pass
          return counter
        """
        counter = 0
        for i in range(2, num + 1, 1):
            total = 0
            for char in str(i):
                total += int(char)

            if total % 2 == 0:
                counter += 1

        return counter
