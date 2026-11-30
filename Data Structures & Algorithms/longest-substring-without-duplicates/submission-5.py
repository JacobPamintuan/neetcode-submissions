class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        seen = set()

        l = 0
        longest = 0

        for r, c in enumerate(s):

            while s[r] in seen:
                seen.remove(s[l])
                l += 1

            seen.add(c)

            longest = max(longest, r-l+1)

        return longest