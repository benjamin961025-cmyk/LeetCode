1class Solution:
2    def searchInsert(self, n: list[int], target: int) -> int:
3        left=0        
4        right=len(n)-1
5        while left<=right:
6            mid=(left+right)//2
7            if n[mid]<target:
8                left=mid+1
9            elif n[mid]>target:
10                right=mid-1
11            else:
12                return mid
13        if target>n[mid]:
14            return mid+1
15        else:
16            return mid