class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.prefixes = [[0 for i in range(len(matrix[0]) + 1)] for j in range(len(matrix) + 1)]
        for row in range(len(matrix) - 1, -1, -1):
            for col in range(len(matrix[0]) - 1, -1, -1):
                self.prefixes[row][col] = (
                    matrix[row][col] +
                    self.prefixes[row][col + 1] + 
                    self.prefixes[row + 1][col] -
                    self.prefixes[row + 1][col + 1]
                )
        
        for row in self.prefixes:
            print(row)

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        return (
            self.prefixes[row1][col1] -
            self.prefixes[row2 + 1][col1] -
            self.prefixes[row1][col2 + 1] +
            self.prefixes[row2 + 1][col2 + 1]
        )


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)