1class Solution:
2    def gameOfLife(self, b: list[list[int]]) -> None:
3        
4        Do not return anything, modify board in-place instead.
5        
6        check0=0
7        check1=0
8        m=len(b) #row
9        n=len(b[0]) #colunm 
10        new = [[-1] * n for i in range(m)]
11        dir=[(-1, -1), (-1, 0), (-1, 1), (0, -1),  (0, 1), (1, -1),  (1, 0),  (1, 1)]
12        for i in range(m):
13            for j in range(n):
14                new[i][j]=b[i][j]
15        for i in range(m):
16            for j in range(n):
17                for k in range(8):
18                    x,y=dir[k]
19                    if 0<=i+x<m and 0<=j+y<n:
20                        if b[i][j]==0:
21                            if b[i+x][j+y]==1:
22                                check0+=1
23                        if b[i][j]==1:
24                            if b[i+x][j+y]==1:
25                                check1+=1
26                if b[i][j]==0:
27                    if check0==3:
28                        new[i][j]=1  
29                if b[i][j]==1:
30                    if check1==2 or check1==3:
31                        new[i][j]=1
32                    else:
33                        new[i][j]=0    
34                check0=0 
35                check1=0 
36        for i in range(m):
37            for j in range(n):
38                b[i][j]=new[i][j]
39
40
41
42        