class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        if len(s1) > len(s2):
            return False

        count1 = Counter(s1)

        l = 0
        count2 = Counter()

        for r, c in enumerate(s2):
            
            count2[c] += 1

            if (r-l+1) > len(s1):
                count2[s2[l]] -= 1
                l += 1

            if (r-l+1) == len(s1) and count1 == count2:
                return True

        return False