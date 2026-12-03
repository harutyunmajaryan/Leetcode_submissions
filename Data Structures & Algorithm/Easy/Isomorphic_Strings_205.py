class Solution(object):
    def isIsomorphic(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """

        mapping = {}
        status = False

        if len(s) != len(t):
            return False

        for index, (char1, char2) in enumerate(zip(s,t)):
            if char1 not in mapping and index != len(s) - 1:
                if char2 in mapping.values():
                    status = False
                    break
                else:
                    mapping[char1] = char2
            elif char1 in mapping:
                if mapping[char1] != char2:
                    status = False
                    break
                else:
                    status = True
                    continue  

            elif char1 not in mapping and index == len(s) - 1:
                if char2 not in mapping.values():
                    status = True
                    break
                else:
                    status = False
                    break

        if s == t:
            status = True

        return status

