1class Solution:
2    def threeSum(self, n: list[int]) -> list[list[int]]:
3        n.sort()
4        a=len(n)
5        ans=[]
6        l=1
7        r=a-1
8        n.append(0)
9        for i in range(a):
10            if i > 0 and n[i] == n[i-1]:
11                continue
12            l=i+1
13            r=a-1
14            if r<=l:
15                break
16            while l<r:
17                total = n[i] + n[l] + n[r]
18                
19                if total == 0:
20                    ans.append([n[i], n[l], n[r]])
21                    l += 1
22                    r -= 1
23                    # 找到答案後，順便把重複的 l 和 r 跳過去
24                    while l < r and n[l] == n[l - 1]:
25                        l += 1
26                    while l < r and n[r] == n[r + 1]:
27                        r -= 1
28                elif total < 0:
29                    l += 1
30                else:
31                    r -= 1
32                    
33        return ans
34
35        