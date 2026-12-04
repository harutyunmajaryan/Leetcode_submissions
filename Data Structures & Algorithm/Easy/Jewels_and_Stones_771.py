class Solution(object):
    def numJewelsInStones(self, jewels, stones):
        """
        :type jewels: str
        :type stones: str
        :rtype: int
        """
        
        counter = 0
        for jewel in jewels:
            for stone in stones:
                if jewel == stone:
                    counter += 1

        return counter
