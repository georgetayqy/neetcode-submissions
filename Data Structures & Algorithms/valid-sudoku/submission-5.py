class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        num_rows, num_cols = len(board), len(board[0])
        rows, cols, boxes = (
            [set() for i in range(num_rows)],
            [set() for i in range(num_cols)],
            [set() for i in range(num_rows)]
        )

        for row in range(num_rows):
            for col in range(num_cols):
                current_cell = board[row][col]
                if current_cell == ".":
                    continue

                # which 3x3 box the current item belongs to
                box_index = (row // 3) * 3 + col // 3

                if (
                    current_cell in rows[row] or
                    current_cell in cols[col] or
                    current_cell in boxes[box_index]
                ):
                    return False

                rows[row].add(current_cell)
                cols[col].add(current_cell)
                boxes[box_index].add(current_cell)

        return True

