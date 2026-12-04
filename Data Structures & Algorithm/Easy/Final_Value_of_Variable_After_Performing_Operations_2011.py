class Solution(object):
    def finalValueAfterOperations(self, operations):
        """
        :type operations: List[str]
        :rtype: int
        """

        init_val = 0
        for oper in operations:
            if oper == "++X" or oper == "X++":
                init_val += 1
            else:
                init_val -=1

        return init_val
