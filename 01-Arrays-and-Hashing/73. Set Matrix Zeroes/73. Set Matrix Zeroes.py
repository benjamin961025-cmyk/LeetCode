1class Solution:
2    def setZeroes(self, m: list[list[int]]) -> None:
3        R = len(m)
4        C = len(m[0])
5        
6        # 優化 1：不開整個二維陣列 a，改用兩個一維清單當標記本
7        zero_r = [False] * R
8        zero_c = [False] * C
9
10        # 第一輪：掃描原矩陣，記下哪一列、哪一行需要歸零
11        for i in range(R):
12            for j in range(C):
13                if m[i][j] == 0:
14                    zero_r[i] = True
15                    zero_c[j] = True
16
17        # 第二輪：只要該列或該行被標記，就把原矩陣該格改成 0
18        for i in range(R):
19            for j in range(C):
20                if zero_r[i] or zero_c[j]:
21                    m[i][j] = 0
22'''
23class Solution:
24    def setZeroes(self, m: list[list[int]]) -> None:
25        
26        Do not return anything, modify matrix in-place instead.
27        
28        a=[[-2]*len(m[0]) for i in range(len(m))]
29        for i in range(len(m)):
30            for j in range(len(m[0])):
31                if m[i][j]==0:
32                    a[i][j]=-1
33        for i in range(len(m)):
34            for j in range(len(m[0])):
35                if a[i][j]==-1:
36                    for c in range(len(m[0])):
37                        if a[i][c]!=-1:
38                            a[i][c]=0
39                    for b in range(len(m)):
40                        if a[b][j]!=-1:
41                            a[b][j]=0
42                    
43        for i in range(len(m)):
44            for j in range(len(m[0])):
45                if a[i][j]==0:
46                    m[i][j]=0
47                if a[i][j]==-1:
48                    m[i][j]=0
49'''