class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        directions = [
            (1, 0),
            (0, 1),
            (-1, 0),
            (0, -1)
        ]


        def search(i, j, idx):
            if idx == len(word):
                return True
            if (i < 0 
                    or i >= len(board) 
                    or j < 0 
                    or j >= len(board[0])
                    or board[i][j] != word[idx]
                    or board[i][j] == "#"):
                return False

         
            
            board[i][j] = "#"
            if idx == len(word)-1:
                return True


            found = False
            for dx, dy in directions:
                found = found or search(i + dx, j + dy, idx+1) 

            board[i][j] = word[idx]

            return found

        for i in range(len(board)):
            for j in range(len(board[0])):
                if search(i,j,0):
                    return True

        return False

                            