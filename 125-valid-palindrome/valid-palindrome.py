import string

class Solution:
    def isPalindrome(self, s: str) -> bool:        
        chars_list = list(string.ascii_lowercase) + ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
        
        left = 0
        right = len(s) - 1
        while left<right:
            left_char = s[left].lower()
            right_char = s[right].lower()

            if left_char not in chars_list:
                left += 1
                continue
            
            if right_char not in chars_list:
                right -= 1
                continue
            
            print(left_char, right_char)
            if left_char != right_char:
                print(left_char, right_char)
                return False
            
            
            left += 1
            right -= 1
        
        return True

