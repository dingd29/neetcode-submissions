class Solution:
    def minWindow(self, s: str, t: str) -> str:
        d1 = defaultdict(int)
        for char in t:
            d1[char] += 1
        d2 = defaultdict(int)
        l = 0
        r = 0
        best_len = float('inf')
        bes_l =0
        have = 0
        need = len(d1)
        while (r<len(s)):
            d2[s[r]] += 1
            if (s[r] in d1 and d2[s[r]] == d1[s[r]]):
                have += 1
            while (have == need):
                if (r-l+1 < best_len):
                    best_len = r-l+1
                    best_l = l
                if (s[l] in d1 and d2[s[l]] == d1[s[l]]):
                    have -= 1
                d2[s[l]] -= 1
                l += 1
            r += 1
        if (best_len == float('inf')):
            return ""
        return s[best_l: best_l+best_len]
       


        