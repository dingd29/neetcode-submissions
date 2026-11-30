class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        d = defaultdict(int)
        l = 0
        res = 0
        for r in range(len(s)):
            d[s[r]] += 1
            m = max(d.values())
            while(r-l+1>m+k):
                d[s[l]]-=1
                l+=1
                m = max(d.values())
            res = max(res, r-l+1)
        return res
                
            
