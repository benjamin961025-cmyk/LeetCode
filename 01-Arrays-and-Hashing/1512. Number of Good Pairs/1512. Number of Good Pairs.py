1class Solution:
2    def numIdenticalPairs(self, nums: list[int]) -> int:
3        a=0
4        for i in range(len(nums)):
5            for j in range(i+1,len(nums)):
6                if nums[i]==nums[j] and i<j:
7                    a+=1
8        return a