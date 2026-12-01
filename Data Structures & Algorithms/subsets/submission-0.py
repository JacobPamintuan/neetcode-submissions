class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        res = []

        def backtrack(idx, subset):
            # Reached end of list
            if idx >= len(nums):
                res.append(subset[:])
                return

            # Include Index
            subset.append(nums[idx])
            backtrack(idx + 1, subset)
            
            # Exclude Index
            subset.pop()
            backtrack(idx + 1, subset)

        backtrack(0, [])
        return res
