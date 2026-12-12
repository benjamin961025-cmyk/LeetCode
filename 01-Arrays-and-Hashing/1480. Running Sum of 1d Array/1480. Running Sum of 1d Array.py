1class Solution:
2    def runningSum(self, nums: list[int]) -> list[int]:
3        Sum=[0]*len(nums)
4        for i in range(len(nums)):
5            for j in range(i+1):
6                Sum[i]+=nums[j]
7        return Sum