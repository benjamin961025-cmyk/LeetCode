1class Solution:
2    def longestOnes(self, nums: list[int], k: int) -> int:
3        a=len(nums)
4        m=0
5        left=0
6        count=0
7        for i in range(a):
8            if nums[i]==0:
9                count+=1
10            while count>k:
11                if nums[left]==0:
12                    count-=1
13                left+=1
14            if count<=k:
15                m=max(m,i-left+1)
16        return m
17
18
19
20
21
22            
23
24
25            
26            
27            
28
29
30        