class Solution(object):
    def maximumWealth(self, accounts):
        """
        :type accounts: List[List[int]]
        :rtype: int
        """
        
        array = []
        for account in accounts:
            total = 0
            for money in account:
                total += money
            array.append(total)

        return max(array)
