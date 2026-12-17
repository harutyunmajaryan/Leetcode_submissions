class Solution(object):
    def isFascinating(self, n):
        """
        :type n: int
        :rtype: bool
        """
        string = ""
        string += str(n) + str(2*n) + str(3*n)
        
        freq_map = {}
        status = False

        if len(string) != 9 or "0" in string:
            return False

        for i in range(1,10,1):
            if str(i) in string and i not in freq_map:
                freq_map[i] = 1
                status = True
            else: 
                status = False
                break
        
        return status
