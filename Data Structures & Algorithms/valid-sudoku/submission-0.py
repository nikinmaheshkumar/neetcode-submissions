class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        cols = {i: [] for i in range(9)}
        boxes = {}
        for row in board:
            vals = []
            for x in row:
                if x != ".":
                    vals.append(x)
            if len(vals) != len(set(vals)):
                return False
            for col in range(9):
                cols[col].append(row[col])
        for col in cols:
            vals = []
            for x in cols[col]:
                if x != ".":
                    vals.append(x)
            if len(vals) != len(set(vals)):
                return False
        for row in range(len(board)):
            for col in range(len(board[row])):
                value = board[row][col]
                box_id = (row // 3, col // 3)
                if box_id not in boxes:
                    boxes[box_id] = []
                if value != ".":
                    boxes[box_id].append(value)
        for i in boxes:
            if len(boxes[i]) != len(set(boxes[i])):
                return False
        return True