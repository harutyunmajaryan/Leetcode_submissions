class Solution(object):
    def checkAlmostEquivalent(self, word1, word2):
        map1 = {}
        map2 = {}

        for char in word1:
            map1[char] = map1.get(char, 0) + 1

        for char in word2:
            map2[char] = map2.get(char, 0) + 1

        for char in "abcdefghijklmnopqrstuvwxyz":
            if abs(map1.get(char, 0) - map2.get(char, 0)) > 3:
                return False

        return True
