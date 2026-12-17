class Solution:
    def isPalindrome(self, s: str) -> bool:
        str = []
        for ch in s:
            if ch.isalnum():
                str.append(ch.lower())
            
        
        return str == str[::-1]
