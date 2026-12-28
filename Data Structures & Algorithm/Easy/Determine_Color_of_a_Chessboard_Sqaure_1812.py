class Solution(object):
    def squareIsWhite(self, coordinates):
        """
        :type coordinates: str
        :rtype: bool
        """

        letter = coordinates[0]
        number = int(coordinates[1])
        letter_map = {}


        for i in range(1,9,1):           #constant time for insertion O(1)
            letter_map[chr(96+i)] = i
        
        number_colour = False
        if number % 2 == 0:
            number_colour = True
        else:
            number_colour = False
        
        letter_colour = False
        if letter_map[letter] % 2 == 0:
            letter_colour = True
        else:
            letter_colour = False

        if number_colour and letter_colour:
            return False
        elif number_colour != letter_colour:
            return True
        elif not number_colour and not letter_colour:
            return False
