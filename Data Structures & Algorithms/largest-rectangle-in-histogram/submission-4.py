class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        max_ar = 0
        lent = len(heights)
        for ind, el in enumerate(heights):
            if not stack:
                stack.append((ind,el))
            else:
                elem=(ind,0)
                while stack and stack[-1][1]>el:
                    elem = stack.pop()
                    ar = elem[1]*(ind-elem[0])
                    max_ar = max(ar, max_ar)
                
                stack.append((elem[0],el))
        if stack:
            while stack:
                elem = stack.pop()
                ar = elem[1]*(lent-elem[0])
                max_ar = max(ar, max_ar)
        return max_ar
