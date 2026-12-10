class Solution(object):
    def plusOne(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """

        """
        So we are given an array called digits what we need to do is to loop through all this digits and append to string. Then we convert this string into int type and increment by one, so if the number is 123 
        it becomes 124. Then we convert into string again and append all these digits into a new array as type int
        """

        integer_string = ""
        for num in digits:
            integer_string += str(num)     #"123"

        integer_int = int(integer_string)         #123
        new_integer_str = str(integer_int + 1)   #"124"
        list = []

        for char in new_integer_str:
            list.append(int(char))  #[1,2,4]

        return list    


