class Solution(object):
    def scoreValidator(self, events):
        """
        :type events: List[str]
        :rtype: List[int]
        """
        """
          All you need to do, is to follow the event constraints and either add values to score or counter based on the rules on Leetcode
          if you reach somewhere where counter is 10 you can imidietly process the array, or break.
          Otherwise, just continue doing the operations until you reach the end of the array.
          Finally, return the score and counter as an array.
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
