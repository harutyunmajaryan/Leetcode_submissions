class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """

        letter_map = {}
        for letter in arr:
            if letter not in letter_map:
                letter_map[letter] = 1
            else:
                letter_map[letter] += 1

        position = 1
        desired_item = ""
        for item in arr:
            if item in letter_map and letter_map[item] == 1:
                if position == k:
                    desired_item = item
                    break
                else:
                    desired_item = ""
                    position += 1

        return desired_item
