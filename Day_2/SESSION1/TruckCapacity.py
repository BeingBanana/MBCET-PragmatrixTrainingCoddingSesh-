class Solution(object):
    def shipWithinDays(self, weights, days):

        left = max(weights)
        right = sum(weights)
        
        while left < right:
            mid = left + (right - left) // 2
            
            # Count how many days are needed with capacity 'mid'
            needed_days = 1
            current_load = 0
            
            for w in weights:
                if current_load + w > mid:
                    needed_days += 1
                    current_load = w
                else:
                    current_load += w
            
            # Adjust binary search boundaries
            if needed_days <= days:
                right = mid      # 'mid' works, try to find a smaller capacity
            else:
                left = mid + 1   # 'mid' is too small, increase capacity
                
        return left
