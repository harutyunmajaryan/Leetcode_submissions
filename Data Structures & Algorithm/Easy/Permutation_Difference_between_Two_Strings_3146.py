class Solution(object):
    def findPermutationDifference(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: int
        """
        index_mapping_s = {}
        index_mapping_t = {}

        for i in range(0, len(s), 1):
            index_mapping_s[s[i]] = i

        for i in range(0, len(t), 1):
            index_mapping_t[t[i]] = i

        total = 0
        for ch in index_mapping_s:
            total += abs(index_mapping_s[ch] - index_mapping_t[ch])

        return total
