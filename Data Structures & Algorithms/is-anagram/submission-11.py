class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        chars = {}
        for c in s:
            chars[c] = chars.get(c, 0) + 1
        
        for c in t:
            chars[c] = chars.get(c, 0) - 1
            if chars[c] == -1:
                return False
        
        for char in chars:
            if chars[char] > 0:
                return False

        return True
        