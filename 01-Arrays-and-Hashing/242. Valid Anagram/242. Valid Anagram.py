1class Solution:
2    def isAnagram(self, s: str, t: str) -> bool:
3        count={}
4        c={}
5        for i in s:
6            count[i]=count.get(i,0)+1
7        for i in t:
8            c[i]=c.get(i,0)+1
9        return c==count
10        