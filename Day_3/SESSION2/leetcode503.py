class Solution:
    def nextGreatII(self, nums):
        n = len(nums)
        # Fill all with -1
        result = [-1] * n
        stack = []
        
        # Traverse array twice to simulate circularity
        for i in range(2 * n):
            curr = nums[i % n]
            
            # Find next greater element
            while stack and nums[stack[-1]] < curr:
                index = stack.pop()
                result[index] = curr
                
            # Push only the first pass indices
            if i < n:
                stack.append(i)
                
        return result

# Main execution
if __name__ == "__main__":
    nums = [1, 2, 1]
    obj = Solution()
    ansStack = obj.nextGreatII(nums)
    print(ansStack)  # Output: [2, -1, 2]
