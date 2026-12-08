class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        d={}
        for x,row in enumerate(board):
            for y,cell in enumerate(row):
                if cell == ".": continue
                b = "abcdefghi"[(y // 3) * 3 + (x // 3)] 
                """print("cell", cell, "x", x, "y", y, "b", b)"""
                if cell in d and (str(x) not in d[cell][0] and str(y) not in d[cell][1] and  b not in d[cell][2]):
                    """print("d[cell][2]", d[cell][2])
                    print("b = ", b)
                    print("cell = ", cell)"""
                    
                    #d[cell].add(str(x)+str(y)+b)
                    d[cell][0].add(str(x))
                    d[cell][1].add(str(y))
                    d[cell][2].add(b)
                elif cell in d and (str(x) in d[cell][0] or str(y) in d[cell][1] or b in d[cell][2]):
                    """print("x" , x)
                    print("y" , y)
                    print("cell" , cell)
                    print(d)"""
                    return False
                else:
                    #d[cell] = set(str(x)+str(y)+b)
                    d[cell] = [set(str(x)),set(str(y)),set(b)]
        print(d)
        return True