class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if (len(s2)<len(s1)):
            return False
        d = defaultdict(int)
        for char in s1:
            d[char] += 1
        l=0
        d2 = defaultdict(int)
        for r in range(len(s2)):
            d2[s2[r]] += 1
            if (r-l == len(s1)-1):
                if (d2 == d):
                    return True
                d2[s2[l]] -= 1
                if (d2[s2[l]]==0):
                    d2.pop(s2[l])
                l+=1
            
        return False

