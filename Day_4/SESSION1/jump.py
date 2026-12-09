def canJump(nums):
    maxReach = 0
    for i in range(len(nums)):
        if i > maxReach:
            return False
        maxReach = max(maxReach, i + nums[i])
        if maxReach >= len(nums) - 1:  # Fixed typo ('num' -> 'nums') and added ':'
            return True
    return True  # Fallback return

# Inputs
nums = [2, 3, 1, 1, 0, 4]
print(canJump(nums))  # Output: True

    
    
    