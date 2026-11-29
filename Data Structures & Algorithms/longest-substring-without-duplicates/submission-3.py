class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        if len(s) in [0,1]:
            return len(s)

        unique = set()
        l = 0
        longest = 0
  
        for r, c in enumerate(s):
            
            while c in unique:
                unique.remove(s[l])
                l += 1

            unique.add(c)
            longest = max(longest, r - l + 1)

        return longest