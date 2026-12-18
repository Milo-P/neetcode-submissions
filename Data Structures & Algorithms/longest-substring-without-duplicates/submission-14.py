class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        res = 0
        seen = set()
        
        for r, char in enumerate(s):
            while char in seen:
                seen.remove(s[l])
                l += 1
            
            seen.add(char)
            res = max(res, r - l + 1)

        return res

        # for i, char in enumerate(s):
        #     for sub_char in s[i:]:
        #         if sub_char in seen:
        #             if len(seen) > len(res):
        #                 res = seen
        #             seen = ""
        #             break
        #         seen += sub_char

        # if len(seen) > len(res):
        #     return len(seen)
        
        # return len(res)