class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []

        def backtrack(start, path):

            def isPalindrome(_s):
                return _s == _s[::-1]

            if start == len(s):
                res.append(path[:])
                return

            for end in range(start, len(s)):

                choice = s[start:end+1]

                if not isPalindrome(choice):
                    continue

                path.append(choice)
                backtrack(end+1, path)

                path.pop()

        backtrack(0, [])

        return res


            
                