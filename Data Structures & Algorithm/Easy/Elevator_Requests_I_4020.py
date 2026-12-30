class Solution(object):
    def elevatorRequests(self, n, requests):
        """
        :type n: int
        :type requests: List[int]
        :rtype: int
        """
        
        init = 0
        time = 0
        for floor in requests:
            time += abs(floor - init)
            init = floor

        return time
