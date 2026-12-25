class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        row_len, col_len = len(matrix[0]), len(matrix)
        
        zero_idxs = []
        for i, row in enumerate(matrix):
            for j, num in enumerate(row):
                if num == 0:
                    zero_idxs.append([i,j])


        # print(zero_idxs)
        filtered_zero_idxs = []
        seen_rows = []
        seen_cols = []
        for i, j in zero_idxs:
            if i in seen_rows:
                seen_rows.append(i)
            
            if j in seen_cols:
                seen_cols.append(j)
            
            else:
                filtered_zero_idxs.append([i,j])
            
        # print(zero_idxs)
        # print(filtered_zero_idxs)

        for i, j in filtered_zero_idxs:
            # Row pass
            row_idx = 0
            while row_idx < row_len:
                # print(row_idx)
                matrix[i][row_idx] = 0
                row_idx += 1

            # Col pass
            col_idx = 0
            while col_idx < col_len:
                matrix[col_idx][j] = 0
                col_idx += 1
