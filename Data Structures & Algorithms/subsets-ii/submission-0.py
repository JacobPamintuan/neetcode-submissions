class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        
        nums.sort()
        res = []
        subset = []

        def backtrack(idx):
            nonlocal res, subset
            
            # Reached end of list
            res.append(subset[:])


            for i in range(idx, len(nums)):
                if i > idx and nums[i] == nums[i-1]:
                    continue

                # Include Index
                subset.append(nums[i])
                backtrack(i + 1)
                
                # Exclude Index
                subset.pop()



# ###


#             for j in range(i, len(candidates)):
#                 if j > i and candidates[j] == candidates[j-1]:
#                     continue
                
#                 if total + candidates[j] > target:
#                     return

#                 curr.append(candidates[j])
#                 backtrack(j + 1, curr, total + candidates[j])
#                 curr.pop()


        backtrack(0)
        return res