class Solution:
    def minJump(self, nums):
        if len(nums) <= 1:
            return 0
            
        jumps = 0
        currReach = 0
        maxReach = 0
        
        for i in range(len(nums) - 1):
            maxReach = max(maxReach, i + nums[i])
            if i == currReach:
                jumps += 1
                currReach = maxReach
                
        return jumps

# Inputs
obj = Solution()
print(obj.minJump([1, 2, 3, 1, 1])) 
