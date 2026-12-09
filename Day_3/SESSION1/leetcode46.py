
class Solution(object):
    def permute(self, nums):
        result = []
        visited = [False] * len(nums)

        self.ops(nums, [], result, visited)
        return result

    def ops(self, nums, curr, result, visited):

        # If all numbers are selected
        if len(curr) == len(nums):
            result.append(curr[:])
            return

        # Check every number
        for i in range(len(nums)):

            # If number is not used
            if visited[i] == False:

                # Take the number
                curr.append(nums[i])
                visited[i] = True

                # Find the next number
                self.ops(nums, curr, result, visited)

                # Undo the choice
                curr.pop()
                visited[i] = False
