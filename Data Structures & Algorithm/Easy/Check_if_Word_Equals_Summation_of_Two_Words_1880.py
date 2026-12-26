class Solution(object):
    def isSumEqual(self, firstWord, secondWord, targetWord):
        """
        :type firstWord: str
        :type secondWord: str
        :type targetWord: str
        :rtype: bool
        """

        char_map = {}
        for i in range(0,26,1):
            char_map[chr(97 + i)] = i
        

        first_number = ""
        second_number = ""
        target_number = ""

        for char in firstWord:
            if char in char_map:
                first_number += str(char_map[char])
        
        for char in secondWord:
            if char in char_map:
                second_number += str(char_map[char])
        
        for char in targetWord:
            if char in char_map:
                target_number += str(char_map[char])
        
        cleaned_first = first_number.lstrip("0") or "0"
        cleaned_second = second_number.lstrip("0") or "0"
        cleaned_target = target_number.lstrip("0") or "0"

        print(cleaned_first, cleaned_second, cleaned_target)

        if int(cleaned_first) + int(cleaned_second) == int(cleaned_target):
            return True
        else:
            return False
