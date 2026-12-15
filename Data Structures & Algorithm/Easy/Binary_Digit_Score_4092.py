class Solution(object):
    def calculateScore(self, a, b):
        """
        :type a: int
        :type b: int
        :rtype: int
        """

        binary_a = format(a, "07b")
        binary_b = format(b, "07b")

        counter_a = 0
        counter_b = 0
        for char in binary_a:
            if char == "1":
                counter_a += 1
        for char in binary_b:
            if char == "1":
                counter_b += 1

        if counter_a > counter_b:
            return counter_a * counter_b
        elif counter_a < counter_b:
            return counter_b / counter_a
        elif counter_a == counter_b:
            return counter_a * counter_b
