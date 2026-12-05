class Solution(object):
    def sortPeople(self, names, heights):
        """
        :type names: List[str]
        :type heights: List[int]
        :rtype: List[str]
        """

        array = []
        people_array = []
        sorted_heights = sorted(heights, reverse = False)

        for person, height in zip(names, heights):
            array.append((person , height))

        for combo in sorted(array, key = lambda item: item[1], reverse = True):
            people_array.append(combo[0])


        return people_array
