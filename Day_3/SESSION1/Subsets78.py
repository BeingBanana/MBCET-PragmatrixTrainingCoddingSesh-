class SubsetsClass:
    def subsets(self, nums):
        results = []
        self.ops(0, nums, [], results)
        return results

    def ops(self, index, nums, curr, result):
        # Add current subset to results
        result.append(curr.copy())
        
        for i in range(index, len(nums)):
            # Choose the element
            curr.append(nums[i])
            
            # Explore further elements
            self.ops(i + 1, nums, curr, result)
            
            # Backtrack (unchoose the element)
            curr.pop()

nums = [1, 2, 3]
obj = SubsetsClass()
ans = obj.subsets(nums)

for i in ans:
    print(i)