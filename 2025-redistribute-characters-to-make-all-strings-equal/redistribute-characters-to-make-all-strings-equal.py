class Solution:
    def makeEqual(self, words: list[str]) -> bool:
        n = len(words)
        char_occurrence = {}

        for word in words:
            for char in word:
                char_occurrence[char] = char_occurrence.get(char, 0) + 1

        for count in char_occurrence.values():
            if count % n != 0:
                return False

        return True
