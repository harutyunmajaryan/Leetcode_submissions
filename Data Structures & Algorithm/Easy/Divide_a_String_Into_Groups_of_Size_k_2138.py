class Solution(object):
    def divideString(self, s, k, fill):
        """
        :type s: str
        :type k: int
        :type fill: str
        :rtype: List[str]
        """

        word = ""
        array = []

        if len(s) >= k and len(s) % k == 0:
            for i in range(0, len(s), k):
                word += s[i: (i+k)]
                array.append(word)
                word = ""

        elif len(s) >= k and len(s) % k != 0:
            for i in range(0, len(s), k):
                word += s[i: (i+k)]
                array.append(word)
                word = ""

            rg = k - (len(s) % k)    
            last_word = s[-(len(s) % k):]
            for _ in range(rg):
                last_word += fill
            array.pop()
            array.append(last_word)    

        elif len(s) < k:
            rg = k - len(s)
            for _ in range(rg):
                s += fill
            array.append(s)


        return array
