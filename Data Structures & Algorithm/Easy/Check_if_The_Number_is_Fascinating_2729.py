class Solution(object):
    def isFascinating(self, n):
        """
        :type n: int
        :rtype: bool
        """

        """
           first of all check if the lenngt of the new string is 9 if not or there is a 0 in string then return false
           Next, iteratere numbers from 1 to 9, including 9, and check if the number is in the string and its not duplicate
           set the status to True, otherwis eif there is no number from 1 to 9 that is inside the string or it contains duplicates
           set the status to False and break immidietly.
           return status at the end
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
