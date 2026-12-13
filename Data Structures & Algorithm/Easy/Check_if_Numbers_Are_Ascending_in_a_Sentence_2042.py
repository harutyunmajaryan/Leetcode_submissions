class Solution(object):
    def areNumbersAscending(self, s):
        """
        :type s: str
        :rtype: bool
        """
        
        array = []
        number_array = []
        s = s.lower()
        word = ""


        for i in range(0, len(s), 1):
            if s[i] == " ":
                array.append(word)
                word = ""
            elif i == len(s) - 1:
                word += s[i]
                array.append(word)
            else:
                word += s[i]

        for word in array:
            if word.isdigit():
                number_array.append(int(word))
        
        for i in range(1, len(number_array), 1):
            if number_array[i] <= number_array[i - 1]:
                return False

        return True
