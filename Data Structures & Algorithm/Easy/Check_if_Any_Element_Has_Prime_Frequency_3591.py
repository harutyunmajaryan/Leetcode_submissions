class Solution(object):
    def checkPrimeFrequency(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """

        number_map = {}
        for num in nums:
            if num not in number_map:
                number_map[num] = 1
            else:
                number_map[num] += 1

        def is_prime(n):
            if n < 2:
                return False
            i = 2
            while i * i <= n:
                if n % i == 0:
                    return False
                i += 1
            return True

        status = False
        for num in number_map:
            if is_prime(number_map[num]):
                status = True
                break

        return status
