1class Solution:
2    def twoSum(self, nums: list[int], target: int) -> list[int]:
3        seen={}
4        for i,x in enumerate(nums):
5            if target-x in seen:
6                return [seen[target-x],i]
7            seen[x]=i
8'''   
9class Solution:
10    def twoSum(self, nums: list[int], target: int) -> list[int]:
11        for i in range(len(nums)):
12            for j in range(i+1,len(nums)):
13                if nums[i]+nums[j]==target:
14                    return [i,j]
15'''
16            