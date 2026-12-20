1class Solution:
2    def maxArea(self, h: list[int]) -> int:
3        max=0
4        b=0
5        a=len(h)
6        l=0
7        r=a-1
8        while l<r:
9            b=min(h[l],h[r])*(r-l)
10            if b>max:
11                max=b
12            if h[l]<h[r]:
13                l+=1
14            else:
15                r-=1
16        return max
17
18        