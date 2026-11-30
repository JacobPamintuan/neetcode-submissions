class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        count1 = {}

        for c in s1:
            count1[c] = 1 + count1.get(c,0)

        l = 0
        count2 = {}

        for r, c in enumerate(s2):
            if c not in count1:
                l = r + 1
                count2.clear()
                continue
            
            count2[c] = 1 + count2.get(c,0)

            while (r-l+1) > len(s1):
                count2[s2[l]] -= 1
                l += 1

            if count1 == count2:
                return True

        return False