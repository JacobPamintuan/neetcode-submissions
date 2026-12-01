class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def backtrack(curr, opened, closed):
            nonlocal n
            if closed > opened or opened > n or closed > n:
                return

            if len(curr) == 2*n:
                res.append(curr)
                return

            curr += "("
            backtrack(curr, opened + 1, closed)

            curr = curr[:-1] + ")"
            backtrack(curr, opened, closed + 1)



        backtrack("", 0, 0)
        return res

            