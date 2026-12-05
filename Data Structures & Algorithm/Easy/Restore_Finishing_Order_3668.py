class Solution(object):
    def recoverOrder(self, order, friends):
        """
        :type order: List[int]
        :type friends: List[int]
        :rtype: List[int]
        """

        array = []
        for o in order:
            if o in friends:
                array.append(o)

        return array
