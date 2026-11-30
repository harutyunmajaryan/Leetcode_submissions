class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """

        number_list = []
        for char in s:
            if char.isdigit():
                number_list.append(int(char))   

        if not number_list:
            return -1
            
        first_max = max(number_list)  
        number_list.remove(first_max)

        for num in number_list[:]:
            if num == first_max:
                number_list.remove(num)
            else:
                pass

        if not number_list:
            return -1
        else:
            return max(number_list)
