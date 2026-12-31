class Solution(object):
    def halvesAreAlike(self, s):
        """
        :type s: str
        :rtype: bool
        """

        vowels = ["a","e","i","o","u","A","E","I","O","U"]

        first_half = s[0:(len(s) / 2)]
        second_half = s[(len(s) / 2):]

        counter_1 = 0
        counter_2 = 0

        for char in first_half:
            if char in vowels:
                counter_1 += 1
        
        for char in second_half:
            if char in vowels:
                counter_2 += 1
        
        if counter_1 == counter_2:
            return True
        else:
            return False
