
class Solution:
    def __init__(self):
        self.stack = []
        self.minStack = []

    def push(self, val):
        self.stack.append(val)

        if not self.minStack or val <= self.minStack[-1]:
            self.minStack.append(val)

    def pop(self):
        if self.stack[-1] == self.minStack[-1]:
            self.minStack.pop()

        self.stack.pop()

    def top(self):
        return self.stack[-1]

    def getMin(self):
        return self.minStack[-1]


# Main
obj = Solution()

obj.push(-2)
obj.push(0)
obj.push(-3)

print(obj.getMin())

obj.pop()

print(obj.top())

print(obj.getMin())
