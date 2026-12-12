1class Solution:
2    def firstUniqChar(self, s: str) -> int:
3        for i,x in enumerate(s):
4            if s.count(x)==1:
5                return i
6                break
7        return -1