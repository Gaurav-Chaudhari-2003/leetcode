class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s) != len(t):
            return False

        char_occ = {}

        for char in s:
            occurence = char_occ.get(char, 0)
            char_occ[char] = occurence+1  

        for char in t:
            if char_occ.get(char, 0) == 0:
                return False
            char_occ[char] -= 1

            # if char_occ[char] == 0:
            #     char_occ.pop(char)
        
        # return len(char_occ) == 0
        return True