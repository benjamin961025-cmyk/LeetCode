1class Solution:
2    def lengthOfLongestSubstring(self, s: str) -> int:
3        a=len(s)
4        b=
5        c=
6        m=0
7        for i in range(a):
8            while s[i] in b:
9                b=b[1:]
10            b+=s[i]
11            m=max(len(b),m)
12            
13        return m
14            
15
16
17        