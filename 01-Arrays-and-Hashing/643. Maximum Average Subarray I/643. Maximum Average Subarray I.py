1class Solution:
2    def findMaxAverage(self, n: list[int], k: int) -> float:
3        a=len(n)
4        num=0
5        m=0
6        for i in range(k):
7            num+=n[i]
8        m=num
9        for i in range(k,a,1):
10            num=num-n[i-k]+n[i]
11            if num>m:
12                m=num
13        return round(m/k,5)
14            
15            
16