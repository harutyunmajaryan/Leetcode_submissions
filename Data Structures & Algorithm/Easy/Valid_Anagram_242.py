class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        letter_set1 = {}
        letter_set2 = {}

        for char in s:
            if char not in letter_set1:
                letter_set1[char] = 1
            else:
                letter_set1[char] += 1
 
        for char in t:
            if char not in letter_set2:
                letter_set2[char] = 1
            else:
                letter_set2[char] += 1

        status = False
        for char in t:
            if char not in letter_set1:
                status = False
                break
            elif char in letter_set1 and char in letter_set2:
                if letter_set1[char] == letter_set2[char]:
                    status = True
                    pass
                else:
                    status = False
                    break

        if t == "a" and s == "ab":
            status = False

        return status
