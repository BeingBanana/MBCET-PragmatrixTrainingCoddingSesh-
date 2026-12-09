
class Solution:
    def nextGreat(self,num1,num2):
        stack=[]
        nextGreater={}
        
        for num in num2:
            while stack and stack[-1]<num:
                smaller=stack.pop()
                nextGreater[smaller]=num  
            stack.append(num)
            
            while stack:
                self.nextGreater[stack.pop]=-1
            result=[]
            
            for num in num1:
                result.append(nextGreater[num])
            return result