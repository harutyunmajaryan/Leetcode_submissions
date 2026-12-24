class Solution(object):
    def areOccurrencesEqual(self, s):
        """
        :type s: str
        :rtype: bool
        """
        
        char_map = {}
        for char in s:
            if char not in char_map:
                char_map[char] = 1
            else:
                char_map[char] += 1
        
        max_val = max(char_map.values())
        status = False
        
        for char in char_map.values():
            if char == max_val:
                status = True
            else:
                status = False
                break
        
        return status
