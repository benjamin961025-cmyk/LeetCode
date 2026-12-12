1class Solution:
2    def twoSum(self, nums: list[int], target: int) -> list[int]:
3        seen={}
4        for i,x in enumerate(nums):
5            if target-x in seen:
6                return [seen[target-x],i]
7            seen[x]=i
8        