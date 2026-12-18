class Solution(object):
    def largestEven(self, s):
        """
        :type s: str
        :rtype: str
        """

        largest_even = -1
        if int(s) % 2 == 0:
            return s
            
        for i in range(1, len(s), 1):
            if int(s[0:i]) % 2 == 0 and int(s[0:i]) > largest_even:
                largest_even = int(s[0:i])

        if largest_even == -1:
            return ""
        else:
            return str(largest_even)
