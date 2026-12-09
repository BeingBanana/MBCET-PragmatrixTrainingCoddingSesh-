class Solution:
    def longestSubstring(self, s: str) -> int:
        left = 0
        maxlength = 0
        hashset = set()
        
        for right in range(len(s)):
            while s[right] in hashset:
                hashset.remove(s[left])
                left += 1
            
            hashset.add(s[right])
            maxlength = max(maxlength, right - left + 1)
            
        return maxlength  # Unindented outside the loop

test_str = "abcabcbb"
sol = Solution()
print(sol.longestSubstring(test_str))  # Output: 3
