
class Solution:
    def isValid(self, str):
        stack = []
        closing = {')': '(', ']': '[', '}': '{'}

        for bracket in str:
            if bracket in closing:
                if not stack or stack.pop() != closing[bracket]:
                    return False
            else:
                stack.append(bracket)

        return not stack


# Main
str = "{{[]}}"
obj = Solution()
print(obj.isValid(str))
