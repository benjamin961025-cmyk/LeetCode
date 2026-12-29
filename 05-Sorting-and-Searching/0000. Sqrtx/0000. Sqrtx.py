1class Solution:
2    def mySqrt(self, x: int) -> int:
3        left=1
4        right=x
5        while right>=left:
6            mid=(left+right)//2
7            if mid*mid>x:
8                right=mid-1
9            elif mid*mid<x:
10                left=mid+1
11            elif mid*mid==x:
12                return mid
13        return right
14        