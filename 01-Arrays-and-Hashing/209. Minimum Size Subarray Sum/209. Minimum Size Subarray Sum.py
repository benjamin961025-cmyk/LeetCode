1class Solution:
2    def minSubArrayLen(self, t: int, n: list[int]) -> int:
3        a=len(n)
4        min_len = float('inf')
5        left=0
6        max=0
7        count=0
8        for right in range(a):
9            max+=n[right]
10            count+=n[right]
11            while max>=t:
12                min_len=min(min_len,right-left+1)
13                max-=n[left]
14                left+=1
15        if count<t:
16            return 0
17        else:
18            return min_len
19        