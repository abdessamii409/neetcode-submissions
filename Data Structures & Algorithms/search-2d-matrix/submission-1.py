class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        top = 0
        bottom = len(matrix)-1

        while top <= bottom:
            mid_y = (top + bottom)//2
            if matrix[mid_y][0] == target:
                return True
            elif matrix[mid_y][0] > target:
                bottom = mid_y - 1
            else:
                if matrix[mid_y][-1] < target:
                    top = mid_y + 1
                elif matrix[mid_y][-1] == target:
                    return True
                else:
                    left = 1
                    right = len(matrix[mid_y]) - 2
                    while left <= right:
                        mid_x = (left + right)//2
                        if matrix[mid_y][mid_x] == target:
                            return True
                        elif matrix[mid_y][mid_x] > target:
                            right = mid_x-1
                        else:
                            left = mid_x+1
                    return False
        return False