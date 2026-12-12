1class Solution:
2    def canConstruct(self, r: str, m: str) -> bool:
3        a=set(r)
4        for i in a:
5            if r.count(i)>m.count(i):
6                return False
7        return True
8               