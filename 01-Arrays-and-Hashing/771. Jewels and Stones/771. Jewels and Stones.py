1class Solution:
2    def numJewelsInStones(self, jewels: str, stones: str) -> int:
3        c=0
4        for i in jewels:
5            for j in stones:
6                if i==j:
7                    c+=1
8        return c
9        