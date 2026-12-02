from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        d = deque()
        res = []
        for i in range (len(nums)):
            num = nums[i]
            while(d and num>nums[d[-1]]):
                d.pop()
            d.append(i)
            
            if (i>=k-1):
                res.append(nums[d[0]])
                if (d[0]<=i-k+1):
                    d.popleft()
        return res


