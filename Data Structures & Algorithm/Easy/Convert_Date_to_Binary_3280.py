class Solution(object):
    def convertDateToBinary(self, date):
        """
        :type date: str
        :rtype: str
        """
        """
        we take the year from indecies 0 to 4, exlusing 4 and convert into binary by the build-in function, called format.
        Then we take the month and day and convert into binary in the same way.
        we return the same format as binary, so year-month-day as binary-binaary-binary
        """

        year = format(int(date[0:4]), "b")

        if date[5:7].startswith("0"):
            month = format(int(date[6:7]), "b")
        else:
            month = format(int(date[5:7]), "b")

        if date[8:10].startswith("0"):
            day = format(int(date[9:10]), "b")
        else:
            day = format(int(date[8:10]), "b")

        return year + "-" + month + "-" + day
