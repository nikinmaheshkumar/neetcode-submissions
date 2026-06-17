from collections import defaultdict
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        boxes = defaultdict(set)

        for row in range(len(board)):
            for col in range(len(board[row])):
                value = board[row][col]
                if value == ".":
                    continue
                boxId = (row // 3, col //3)
                if value in rows[row] or value in cols[col] or value in boxes[boxId]:
                    return False
                rows[row].add(value)
                cols[col].add(value)
                boxes[boxId].add(value)
        return True