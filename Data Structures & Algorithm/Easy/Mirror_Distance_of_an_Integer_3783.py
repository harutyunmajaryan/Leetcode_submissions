class Solution(object):
    def mirrorDistance(self, n):
        """
        :type n: int
        :rtype: int
        """

        n = str(n)
        reversed_n = n[::-1]

        starting_index = 0
        if reversed_n.startswith("0"):
            for i in range(0, len(n), 1):
                if reversed_n[i] == "0":
                    starting_index += 1
                else:
                    break


        new_n = ""
        new_n += reversed_n[starting_index:]
        return abs(int(n) - int(new_n))
