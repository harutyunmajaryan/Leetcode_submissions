class Solution(object):
    def scoreValidator(self, events):
        """
        :type events: List[str]
        :rtype: List[int]
        """

        score = 0
        counter = 0

        for event in events:
            if counter == 10:
                break
            else:
                if event in ["0","1","2","3","4","6"]:
                    score += int(event)
                elif event == "W":
                    counter += 1
                elif event == "WD" or event == "NB":
                    score += 1

        return [score, counter]
