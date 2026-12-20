class Solution(object):
    def repeatedCharacter(self, s):
        """
        :type s: str
        :rtype: str
        """

        """
        So, we find the frequencies of each number appearing int he string, then we create a map with values which are the numbers and key which are the number of occurancies in the string.
        Then we return first number that occurs exactly 2 times.
        """

        char_map = {}

        letter = ""
        for char in s:
            if char not in char_map:
                char_map[char] = 1
            else:
                char_map[char] += 1

            if char_map[char] == 2:
                letter = char
                break

        return char
