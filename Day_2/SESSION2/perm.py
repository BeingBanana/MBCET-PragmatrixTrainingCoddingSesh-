class Solution:
    def PermutationInString(self,s1,s2):
        n1, n2 = len(s1), len(s2)
        if n1>n2:
            return False
        s1Count=[0]*26
        windowCount=[0]*26
        
        for i in range(n1):
            s1Count[ord(s1[i])-ord('a')]+=1
            
            windowCount[ord(s2[i])-ord('a')]+=1
        #First Window    
        if s1Count == windowCount:
            return True
        #Slide thw window
        for right in range(n1,n2):
            windowCount[ord(s2[right])-ord('a')]+=1 # for right
            left=right-n1
            windowCount[ord(s2[left])-ord('a')]-=1 # for left
            
            if s1Count ==windowCount:
                return True
        return False
                
s1="ab"
s2 = "eidbaooo"        
s=Solution()
print(s.PermutationInString(s1,s2))    
        