1class Solution:
2    def twoSum(self, n: list[int], t: int) -> list[int]:
3        a=len(n)
4        b=0
5        for i in range(a):
6            if n[i]==n[i-1] and i!=0:
7                continue
8            b=t-n[i]
9            for j in range(i+1,a,1):
10                if n[j]==b:
11                    return [i+1,j+1]
12                else :
13                    if n[j]==n[i]:
14                        continue
15'''
16class Solution:
17    def twoSum(self, numbers: list[int], target: int) -> list[int]:
18        lo, hi = 0, len(numbers) - 1
19
20        while lo < hi:
21            total = numbers[lo] + numbers[hi]
22
23            if total == target:
24                return [lo + 1, hi + 1]
25            if total < target:
26                lo += 1
27            else:
28                hi -= 1
29
30        return []
31'''   
32        