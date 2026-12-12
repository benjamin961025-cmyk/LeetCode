1from collections import Counter
2class Solution:
3    def majorityElement(self, nums: list[int]) -> int:
4        a=Counter(nums)
5        for i,x in enumerate(nums):
6            if a[x]>len(nums)/2:
7                return x
8        