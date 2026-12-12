1class Solution:
2    def rotate(self, m: list[list[int]]) -> None:
3        
4        Do not return anything, modify matrix in-place instead.
5        
6        a=[[0 for b in range(len(m))] for i in range(len(m))]
7        for i in range(len(m)):
8            for j in range(len(m)):
9                a[j][len(m)-1-i]=m[i][j]
10        for r in range(len(m)):
11            for c in range(len(m)):
12                m[r][c] = a[r][c]