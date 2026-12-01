class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        res = []
        subset = []

        def backtrack(idx):
            nonlocal res, subset
            
            # Reached end of list
            if idx >= len(nums):
                res.append(subset[:])
                return

            # Include Index
            subset.append(nums[idx])
            backtrack(idx + 1)
            
            # Exclude Index
            subset.pop()
            backtrack(idx + 1)

        backtrack(0)
        return res
