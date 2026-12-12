1class Solution:
2    def spiralOrder(self, m: list[list[int]]) -> list[int]:
3        ans = []  # 改名避免覆蓋 Python 內建的 list() 函式
4        rows = len(m)  # 矩陣總列數（高度）
5        cols = len(m[0])  # 矩陣總行數（寬度）
6
7        # 建立同尺寸全為 0 的標記矩陣（0 代表未走過，1 代表已走過）
8        visited = [[0] * cols for _ in range(rows)]
9
10        # 計算需要剝幾圈（以列數推算總圈數）
11        if rows % 2 == 0:
12            layers = rows // 2
13        else:
14            layers = rows // 2 + 1
15
16        for i in range(layers):
17            # 1. 往右走：最上面一列
18            for j in range(i, cols - i):
19                if visited[i][j] == 1:
20                    break
21                ans.append(m[i][j])
22                visited[i][j] = 1
23
24            # 2. 往下走：最右邊一行
25            right_col = cols - i - 1
26            for a in range(1 + i, rows - i):
27                if right_col < 0 or visited[a][right_col] == 1:
28                    break
29                ans.append(m[a][right_col])
30                visited[a][right_col] = 1
31
32            # 若列數為奇數且已走到最內圈，無須再往左走
33            if rows % 2 == 1 and i == rows // 2:
34                break
35
36            # 3. 往左走：最下面一列
37            bottom_row = rows - i - 1
38            for b in range(cols - i - 2, i - 1, -1):
39                if visited[bottom_row][b] == 1:
40                    break
41                ans.append(m[bottom_row][b])
42                visited[bottom_row][b] = 1
43
44            # 若行數為奇數且已走到最內圈，無須再往上走
45            if cols % 2 == 1 and i == cols // 2:
46                break
47
48            # 4. 往上走：最左邊一行
49            for c in range(rows - i - 1, i + 1, -1):
50                if i > cols - 1 or visited[c - 1][i] == 1:
51                    break
52                ans.append(m[c - 1][i])
53                visited[c - 1][i] = 1
54
55        return ans
56'''
57class Solution:
58    def spiralOrder(self, m: list[list[int]]) -> list[int]:
59        list=[]
60        x=[[0]*len(m[0]) for i in range(len(m))]
61        e=0
62        if len(m)%2==0:
63            e=len(m)//2
64        else:
65            e=len(m)//2+1
66 
67 
68        for i in range(e):
69            for j in range(i,len(m[0])-i,1):
70                if x[i][j]==1:
71                    break
72                else:
73                    list.append(m[i][j])
74                    x[i][j]=1
75            for a in range(1+i,len(m)-i):
76                if len(m[0])-i-1<0:
77                    break
78                if x[a][len(m[0])-i-1]==1:
79                    break
80                else:
81                    list.append(m[a][len(m[0])-i-1])
82                    x[a][len(m[0])-i-1]=1
83            if len(m)%2==1 and i==len(m)//2+1-1:
84                break
85            else:
86                for b in range(len(m[0])-i-2,-1+i,-1):
87                    if x[len(m)-i-1][b]==1:
88                        break
89                    else:
90                        list.append(m[len(m)-i-1][b])
91                        x[len(m)-i-1][b]=1
92            if len(m[0])%2==1 and i==len(m[0])//2+1-1:
93                break
94            else:
95                for c in range(len(m)-i-1,i+1,-1):
96                    if i>len(m[0])-1:
97                        break
98                    if x[c-1][i]==1:
99                        break
100                    else:
101                        list.append(m[c-1][i])
102                        x[c-1][i]=1
103        return list
104            
105'''