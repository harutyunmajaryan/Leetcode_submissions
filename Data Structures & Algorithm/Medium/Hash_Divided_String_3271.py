class Solution(object):
    def stringHash(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: str
        """
        s = s.lower()
        new_string = ""
        char_map = {}

        for i in range(0, 27, 1):
            if chr(i) not in char_map:
                char_map[chr(97 + i)] = i
            
        total = 0
        for i in range(0, len(s), k):
            for j in range(i, i + k, 1):
                if s[j] in char_map:
                    total += char_map[s[j]]

            number = total % 26
            key = next((k for k, v in char_map.items() if v == number), None)
            new_string += key
            total = 0 
        
        return new_string
