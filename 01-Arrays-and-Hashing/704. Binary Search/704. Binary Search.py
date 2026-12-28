1class Solution:
2    def search(self, n: list[int], target: int) -> int:
3        left=0
4        right=len(n)
5        while right>left:
6            mid=(left+right)//2
7            if n[mid]<target:
8                left=mid+1
9            if n[mid]>target:
10                right=mid  
11            if n[mid]==target:
12                return mid
13        return -1   
14        