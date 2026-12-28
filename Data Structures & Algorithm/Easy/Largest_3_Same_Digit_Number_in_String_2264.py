class Solution(object):
    def largestGoodInteger(self, num):
        """
        :type num: str
        :rtype: str
        """

        array = []
        word = ""
        for i in range(0, len(num), 1):
            if i + 2 <= len(num) - 1:
                if num[i] == num[i+1] and num[i+1] == num[i+2]:
                    word += (3 * num[i])
                    array.append(int(word))
                    word = ""
        
        if not array:
            return ""
        
        max_string = str(max(array))
        if max_string == "0":
            return "000"
        else:
            return max_string
