1# The isBadVersion API is already defined for you.
2# def isBadVersion(version: int) -> bool:
3
4class Solution:
5    def firstBadVersion(self, n: int) -> int:
6        left=1
7        right=n
8        while right>=left:
9            mid=(left+right)//2
10            if isBadVersion(mid):
11                right=mid-1
12            else:
13                left=mid+1
14        return left
15
16        