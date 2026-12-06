class Solution:
    def leastBricks(self, wall: List[List[int]]) -> int:
        edge_freq={0:0}
        for row in wall:
            ed_calc=0
            for i in range(len(row)-1):
                ed_calc+=row[i]
                edge_freq[ed_calc] = edge_freq.get(ed_calc,0) + 1
        print(edge_freq)
        return len(wall) - max(edge_freq.values())