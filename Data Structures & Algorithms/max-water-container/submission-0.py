class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l,r = 0, len(heights)-1
        v = 0
        while(l<r):
            cur_vol = (r-l)*min(heights[l],heights[r])
            if cur_vol>v:
                v = cur_vol
            if heights[l]<heights[r]:
                l+=1
            else:
                r-=1
        return v