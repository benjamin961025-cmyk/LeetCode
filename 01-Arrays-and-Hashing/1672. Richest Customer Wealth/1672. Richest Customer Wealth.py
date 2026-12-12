1class Solution:
2    def maximumWealth(self, accounts: list[list[int]]) -> int:
3        max=0
4        w=0
5        for i in range(len(accounts)):
6            for j in range(len(accounts[0])):
7                w+=accounts[i][j]
8            if w>max:
9                max=w
10            w=0
11        return max
12'''
13class Solution:
14    def maximumWealth(self, accounts: list[list[int]]) -> int:
15        return max([sum(customer) for customer in accounts])
16'''
17        