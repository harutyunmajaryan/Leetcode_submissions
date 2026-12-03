import string
class Solution:
    def mostCommonWord(self, paragraph: str, banned: list[str]) -> str:

        word_map = {}
        word = ""
        paragraph = paragraph.lower().translate(str.maketrans(string.punctuation, " " * len(string.punctuation)))

        for i in range(0, len(paragraph), 1):
            if i <= len(paragraph) - 1:
                if paragraph[i] == " " or i == len(paragraph) - 1:
                    if i == len(paragraph) - 1 and paragraph[i] != " ":
                        word += paragraph[i]
                    if word:
                        if word not in word_map:
                            word_map[word] = 1
                            word = ""
                        else:
                            word_map[word] += 1
                            word = ""
                    else:
                        word = ""
                else:
                    word += paragraph[i]


        if not banned:
            output = max(word_map, key = word_map.get)
            return output
        else:
            for banned_word in banned:
                if banned_word in word_map:
                    word_map[banned_word] = 0
                else:
                    pass

            return max(word_map, key = word_map.get)
