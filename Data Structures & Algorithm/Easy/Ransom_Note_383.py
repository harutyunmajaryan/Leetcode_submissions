class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        """
        :type ransomNote: str
        :type magazine: str
        :rtype: bool
        """

        ransom_map = {}
        magazine_map = {}

        for char in ransomNote:
            if char not in ransom_map:
                ransom_map[char] = 1
            else:
                ransom_map[char] += 1
        
        for char in magazine:
            if char not in magazine_map:
                magazine_map[char] = 1
            else:
                magazine_map[char] += 1

        status = False
        for char in ransomNote:
            if char not in magazine_map:
                status = False
                break
            elif char in magazine_map:
                if ransom_map[char] <= magazine_map[char]:
                    status = True
                else:
                    status = False
                    break

        return status
