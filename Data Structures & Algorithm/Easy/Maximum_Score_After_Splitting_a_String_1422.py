class Solution(object):
    def maxScore(self, s):
        """
        :type s: str
        :rtype: int
        """


        best_score = 0

        for i in range(1, len(s), 1):
            left_substring = s[:i]
            right_substring = s[i:]

            counter_0 = left_substring.count("0")
            counter_1 = right_substring.count("1")

            score = counter_0 + counter_1
            if score > best_score:
                best_score = score

        return best_score
