class Solution:
    def trap(self, height: List[int]) -> int:
        trapped = 0
        length = len(height)
        pref = [0]*length
        suf = [0]*length
        pref[0] = height[0]
        suf[-1] = height[-1]
        i, j = 1,length-2
        for _ in range(1,length):
            if height[i]>pref[i-1]:
                pref[i] = height[i]
            else:
                pref[i] = pref[i-1]
            i+=1
            if height[j] > suf[j+1]:
                suf[j] = height[j]
            else:
                suf[j] = suf[j+1]
            j-=1
        # print("pref: "+str(pref))
        # print("suf: "+str(suf))
        for ind, val in enumerate(height):
            trapped+= max(0,min(pref[ind], suf[ind])-val)
        
        return trapped

            
