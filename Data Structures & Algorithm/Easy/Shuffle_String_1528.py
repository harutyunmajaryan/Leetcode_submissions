class Solution(object):
    def restoreString(self, s, indices):
        """
        :type s: str
        :type indices: List[int]
        :rtype: str
        """

	"""
	So you take 2 pointers and loop one in characters and the otherone in the array of indecies
	The reason I can use zip built-in function, is because the size of character array and the index array is the same
	Then you create another array and store tuple of character and its index.
	You sort them by respect to indices, and iterate through the tupils, by taking characters only and adding to an empty string called string.
	return string at the end
	"""


        array = []
        for char, index in zip(s, indices):
            array.append((char, index))

        array = sorted(array, key = lambda pair: pair[1], reverse = False)
        string = ""    
        for pair in array:
            string += pair[0]

        return string
