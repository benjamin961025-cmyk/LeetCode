1class Solution:
2    def dailyTemperatures(self, t: list[int]) -> list[int]:
3        stack=[]
4        res=[0]*len(t)
5        for i,num in enumerate(t):
6            while len(stack)>0 and t[stack[-1]]<num:
7                max=stack.pop()
8                res[max]=i-max
9            stack.append(i)
10        return res
11        