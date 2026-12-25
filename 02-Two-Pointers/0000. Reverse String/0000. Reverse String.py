1class Solution:
2    def reverseString(self, s: list[str]) -> None:
3        
4        Do not return anything, modify s in-place instead.
5        
6        a=len(s)
7        for i in range(a//2):
8            b=s[i]
9            s[i]=s[a-i-1]
10            s[a-i-1]=b
11        return s
12
13
14
15
16        