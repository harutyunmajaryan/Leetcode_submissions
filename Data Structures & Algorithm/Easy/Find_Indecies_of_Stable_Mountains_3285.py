class Solution(object):
    def stableMountains(self, height, threshold):
        """
        :type height: List[int]
        :type threshold: int
        :rtype: List[int]
        """
        

        index_array = []
        for i in range(0, len(height) - 1, 1):
            if height[i] > threshold:
                index_array.append(i + 1)

        return index_array
