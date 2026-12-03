class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        boxes = defaultdict(set)

        for r in range(len(board)):
            for c in range(len(board)):
                tile = board[r][c]
                if tile != ".":
                    if tile in rows[r] or tile in cols[c] or tile in boxes[(r//3, c//3)]:
                        return False
                    
                    rows[r].add(tile)
                    cols[c].add(tile)
                    boxes[(r//3, c//3)].add(tile)
        
        return True

