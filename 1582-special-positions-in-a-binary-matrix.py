class Solution:
    def numSpecial(self, mat: List[List[int]]) -> int:
        columns = [sum(column) for column in zip(*mat)]
        return sum(sum(row) == 1 and columns[row.index(1)] == 1 for row in mat)
