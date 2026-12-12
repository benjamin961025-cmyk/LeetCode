1class Solution:
2    def singleNumber(self, nums: list[int]) -> int:
3        a=0
4        for i in nums:
5            a^=i
6        return a
7        