class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        chars = set()
        l=0
        r=0
        res = 0
        while(r<len(s)):
            if(s[r] not in chars):
                chars.add(s[r])
                
            else:
                while (s[l]!=s[r]):
                    chars.remove(s[l])
                    l+=1
                l+=1
            res = max(res, r-l+1)
            r+=1
        return res