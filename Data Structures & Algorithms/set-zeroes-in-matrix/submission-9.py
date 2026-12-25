class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        num_rows, num_cols = len(matrix), len(matrix[0])
        
        zero_idx_rows = []
        zero_idx_cols = []
        for i, row in enumerate(matrix):
            for j, num in enumerate(row):
                if num == 0:
                    if i not in zero_idx_rows:
                        zero_idx_rows.append(i)
                    if j not in zero_idx_cols:
                        zero_idx_cols.append(j)

        print(zero_idx_rows, "\n\n", zero_idx_cols)

        # print(zero_idxs)
        # print(filtered_zero_idxs)

        for row in zero_idx_rows:
            # Row pass
            for col_idx in range(num_cols):
                matrix[row][col_idx] = 0

        for col in zero_idx_cols:
            # Col pass
            for row_idx in range(num_rows):
                matrix[row_idx][col] = 0
