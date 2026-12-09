class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        """
        :type candies: List[int]
        :type extraCandies: int
        :rtype: List[bool]
        """

        max_candy = max(candies)
        boolean_array = []

        if not candies:
            return []

        for num in candies:
            if num + extraCandies >= max_candy:
                boolean_array.append(True)
            else:
                boolean_array.append(False)

        return boolean_array
