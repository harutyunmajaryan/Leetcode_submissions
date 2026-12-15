class Solution(object):
    def frequencySort(self, s):
        """
        :type s: str
        :rtype: str
        """
        char_map = {}
        for char in s:
            if char not in char_map:
                char_map[char] = 1
            else:
                char_map[char] += 1
        
        new_map = sorted(char_map, key = lambda k: char_map[k], reverse = True)
        output = ""

        for key in new_map:
            for _ in range(char_map[key]):
                output += key

        return output
