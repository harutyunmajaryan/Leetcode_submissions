class Solution(object):
    def digitCount(self, num):
        """
        :type num: str
        :rtype: bool
        """

        number_map = {}
        for number in num:
            if number not in number_map:
                number_map[number] = 1
            else:
                number_map[number] += 1
     
        status = False
        for i in range(0, len(num), 1):
            if str(i) in number_map:
                if number_map[str(i)] == int(num[i]):
                    status = True
                else:
                    status = False
                    break
            else:
                if int(num[i]) == 0:
                    status = True
                else:
                    status = False
                    break

        return status
