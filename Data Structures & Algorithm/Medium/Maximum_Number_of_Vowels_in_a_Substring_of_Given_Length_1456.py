class Solution(object):
    def maxVowels(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        """
        We need to divide the string into k chanks and find the total number of vowels in each substring.
        return the maximum number of vowels that appear in each substring.
        """
        vowels = {"a", "e", "i", "o", "u"}
        counter = sum(1 for ch in s[:k] if ch in vowels)
        max_val = counter

        for i in range(k, len(s)):
            if s[i] in vowels:
                counter += 1
            if s[i - k] in vowels:
                counter -= 1
            if counter > max_val:
                max_val = counter

        return max_val
