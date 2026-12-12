1class Solution:
2    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
3        lis=[]
4        boo=[]
5        for i in range(len(candies)):
6            lis.append(candies[i]+extraCandies)
7            a=True
8            for j in range(len(candies)):
9                if lis[i]<candies[j]:
10                    a=False
11                    break
12                
13            boo.append(a)
14                    
15        return boo