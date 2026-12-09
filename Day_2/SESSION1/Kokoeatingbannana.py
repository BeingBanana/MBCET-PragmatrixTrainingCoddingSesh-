class Solution(object):
    def minEatingSpeed(self, piles, h):

        if not piles:
            return 0
        left = 1  # min no of banana 
        right = max(piles)  # max no of banana
        while left<right:
            mid = left+(right-left)//2
            hours = 0
            for bunch in piles:
                hours+=(bunch+mid-1)//mid
            if hours <= h:
                right = mid
            else:
                left = mid+1
        return left      
        
        
        
        
        
        
