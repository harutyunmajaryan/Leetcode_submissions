class Solution(object):
    def selfDividingNumbers(self, left, right):
        """
        :type left: int
        :type right: int
        :rtype: List[int]
        """

        array = []

        for number in range(left, right + 1, 1):
            for char in str(number):
                status = False
                if char != "0" and number % int(char) == 0:
                    status = True
                else:
                    break

            if status:
                array.append(number)

        return array
