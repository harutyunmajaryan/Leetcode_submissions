class Solution(object):
    def countConsistentStrings(self, allowed, words):
        """
        :type allowed: str
        :type words: List[str]
        :rtype: int
        """
        
        allowed_chars = []
        for char in allowed:
            if char not in allowed_chars:
                allowed_chars.append(char)
            else:
                pass
        
        total_gathered = []
        status = False
        for word in words:
            for char in word:
                if char not in allowed_chars:
                    status = False
                    break
                else:
                    status = True

            if status:
                total_gathered.append(word)

        return len(total_gathered)
