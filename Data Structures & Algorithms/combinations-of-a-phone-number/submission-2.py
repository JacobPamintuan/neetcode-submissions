class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        
        if not digits:
            return []

        numMap = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }

        res = []
        path = []

        def backtrack(idx):

            if idx >= len(digits):
                res.append("".join(path))
                return

            for letter in numMap[digits[idx]]:
                path.append(letter)
                backtrack(idx + 1)
                path.pop()

        backtrack(0)

        return res
