class Solution(object):
    def thousandSeparator(self, n):
        """
        :type n: int
        :rtype: str
        """

        n = str(n)

        if len(n) <= 3:
            return n
        else:
            new_n = ""
            numbers = ""
            n = n[::-1]
            counter = 0

            for i in range(0, len(n), 1):
                numbers += n[i]
                counter += 1
                if counter == 3:
                    new_n += numbers + "."
                    counter = 0
                    numbers = ""

            if numbers:
                new_n += numbers

        return new_n[::-1].lstrip(".")
