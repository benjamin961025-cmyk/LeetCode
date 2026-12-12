1class Solution:
2    def productExceptSelf(self, n: list[int]) -> list[int]:
3        a=len(n)
4        b=[1]*a
5        left=1
6        for i in range(a):
7            b[i]=left
8            left*=n[i]
9        right=1
10        for i in range(a-1,-1,-1):
11            b[i]*=right
12            right*=n[i]
13        return b
14