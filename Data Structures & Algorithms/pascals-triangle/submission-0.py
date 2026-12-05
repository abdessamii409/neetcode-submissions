class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        triangle=[[1]]
        for i in range(numRows-1):
            row = [1] * (len(triangle) + 1)
            for j in range(1, len(triangle)):
                row[j] = triangle[-1][j] + triangle[-1][j-1]
            triangle.append(row)
        return triangle